#!/usr/bin/env python3
"""Restore trained model weights from base64 text and verify them.

Verification has two layers:

1. Byte identity: SHA-256 and byte length against models/manifest.json.
2. Checkpoint metadata: the expected top-level keys, state_dict keys,
   class list (exact order), tensor shapes and dtypes, and
   run/stage/seed/provenance values recorded in the manifest under
   "expected_metadata" are checked against the checkpoint itself.

Layer 2 never unpickles or executes checkpoint content. A .pt file is
a zip archive whose data.pkl is a pickle stream; this script walks
that stream's opcodes with pickletools (which reads, never executes)
and simulates the pickle stack with inert placeholders: dicts, lists,
tuples and scalars are reconstructed, tensor rebuild calls become
(shape, dtype) records taken from the storage class and size tuple in
the stream, and every other callable becomes an opaque marker. That
is enough to verify keys, class order, tensor shapes/dtypes and
scalar metadata without loading the checkpoint. mean/std numeric
tensor values live in the zip storage entries and are not decoded
here; unrecorded expected values are reported as unverified, never
silently treated as checked.

The weights are stored as base64 text because the repository upload
path accepts UTF-8 text only. Loading a .pt file with PyTorch can
execute code contained in it, so only load weights from a source you
trust, preferably with weights_only=True where the format allows it.
"""
import base64
import hashlib
import io
import json
import pathlib
import pickletools
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent

_STORAGE_DTYPES = {
    "FloatStorage": "float32", "DoubleStorage": "float64",
    "HalfStorage": "float16", "BFloat16Storage": "bfloat16",
    "LongStorage": "int64", "IntStorage": "int32",
    "ShortStorage": "int16", "CharStorage": "int8",
    "ByteStorage": "uint8", "BoolStorage": "bool",
}


class _Global:
    def __init__(self, name):
        self.name = name


class _Tensor:
    def __init__(self, shape, dtype):
        self.shape = list(shape)
        self.dtype = dtype


class _Opaque:
    pass


class _Dtype:
    def __init__(self, code):
        self.code = code


_NP_DTYPES = {"f4": "float32", "f8": "float64", "f2": "float16",
              "i8": "int64", "i4": "int32", "i2": "int16",
              "i1": "int8", "u1": "uint8", "b1": "bool"}


_MARK = object()


def _simulate(stream):
    """Reconstruct inert structure from a pickle stream, executing nothing.

    Returns the reconstructed top-level object, or None if the stream
    uses opcodes outside the inert subset understood here.
    """
    stack, memo = [], {}
    try:
        for opcode, arg, _pos in pickletools.genops(stream):
            name = opcode.name
            if name in ("PROTO", "FRAME"):
                continue
            elif name == "STOP":
                return stack[-1] if stack else None
            elif name == "MARK":
                stack.append(_MARK)
            elif name in ("BINUNICODE", "SHORT_BINUNICODE", "UNICODE",
                          "BINBYTES", "SHORT_BINBYTES", "BININT", "BININT1",
                          "BININT2", "INT", "LONG", "LONG1", "LONG4",
                          "BINFLOAT", "FLOAT"):
                stack.append(arg)
            elif name == "NONE":
                stack.append(None)
            elif name == "NEWTRUE":
                stack.append(True)
            elif name == "NEWFALSE":
                stack.append(False)
            elif name == "EMPTY_DICT":
                stack.append({})
            elif name == "EMPTY_LIST":
                stack.append([])
            elif name == "EMPTY_TUPLE":
                stack.append(())
            elif name == "EMPTY_SET":
                stack.append(set())
            elif name in ("GLOBAL", "STACK_GLOBAL"):
                if name == "GLOBAL":
                    stack.append(_Global(arg))
                else:
                    mod, qual = stack.pop(), stack.pop()
                    stack.append(_Global(f"{mod} {qual}"))
            elif name in ("BINPUT", "PUT", "LONG_BINPUT", "MEMOIZE"):
                memo[arg if arg is not None else len(memo)] = stack[-1]
            elif name in ("BINGET", "GET", "LONG_BINGET"):
                stack.append(memo[arg])
            elif name in ("TUPLE", "LIST", "SET", "FROZENSET"):
                items = []
                while stack[-1] is not _MARK:
                    items.append(stack.pop())
                stack.pop()
                items.reverse()
                stack.append(tuple(items) if name == "TUPLE" else
                             list(items) if name == "LIST" else set(items))
            elif name in ("TUPLE1", "TUPLE2", "TUPLE3"):
                n = int(name[-1])
                stack[-n:] = [tuple(stack[-n:])]
            elif name == "DICT":
                items = []
                while stack[-1] is not _MARK:
                    items.append(stack.pop())
                stack.pop()
                items.reverse()
                stack.append(dict(zip(items[::2], items[1::2])))
            elif name == "SETITEM":
                value, key = stack.pop(), stack.pop()
                if isinstance(stack[-1], dict):
                    stack[-1][key] = value
            elif name == "SETITEMS":
                items = []
                while stack[-1] is not _MARK:
                    items.append(stack.pop())
                stack.pop()
                items.reverse()
                if isinstance(stack[-1], dict):
                    stack[-1].update(zip(items[::2], items[1::2]))
            elif name == "APPEND":
                value = stack.pop()
                if isinstance(stack[-1], list):
                    stack[-1].append(value)
            elif name == "APPENDS":
                items = []
                while stack[-1] is not _MARK:
                    items.append(stack.pop())
                stack.pop()
                items.reverse()
                if isinstance(stack[-1], list):
                    stack[-1].extend(items)
            elif name == "ADDITEMS":
                items = []
                while stack[-1] is not _MARK:
                    items.append(stack.pop())
                stack.pop()
                if isinstance(stack[-1], set):
                    stack[-1].update(items)
            elif name in ("PERSID", "BINPERSID"):
                # torch storage persistent id: ('storage', StorageClass,
                # key, location, numel) -> inert storage record.
                pid = arg if name == "PERSID" else stack.pop()
                if (isinstance(pid, tuple) and len(pid) >= 2
                        and pid[0] == "storage"
                        and isinstance(pid[1], _Global)):
                    cls = pid[1].name.split()[-1]
                    stack.append(_Tensor([], _STORAGE_DTYPES.get(cls, cls)))
                else:
                    stack.append(_Opaque())
            elif name == "REDUCE":
                args, func = stack.pop(), stack.pop()
                fname = func.name if isinstance(func, _Global) else ""
                if fname.endswith("_rebuild_tensor_v2") and isinstance(args, tuple) \
                        and len(args) >= 3 and isinstance(args[0], _Tensor):
                    stack.append(_Tensor(list(args[2]), args[0].dtype))
                elif fname.endswith("_rebuild_tensor") and isinstance(args, tuple) \
                        and len(args) >= 3 and isinstance(args[0], _Tensor):
                    stack.append(_Tensor(list(args[2]), args[0].dtype))
                elif fname.endswith("OrderedDict"):
                    stack.append({})
                elif fname.endswith("numpy dtype") and isinstance(args, tuple) \
                        and args and isinstance(args[0], str):
                    stack.append(_Dtype(args[0]))
                elif fname.endswith("_reconstruct"):
                    # numpy array placeholder; shape/dtype arrive via BUILD.
                    stack.append(_Tensor([], None))
                else:
                    stack.append(_Opaque())
            elif name == "BUILD":
                state = stack.pop()
                if isinstance(stack[-1], dict) and isinstance(state, dict):
                    stack[-1].update(state)
                elif isinstance(stack[-1], _Tensor) and isinstance(state, tuple) \
                        and len(state) >= 3 and isinstance(state[1], tuple):
                    # numpy __setstate__: (version, shape, dtype, ...)
                    stack[-1].shape = list(state[1])
                    dtype = state[2]
                    if isinstance(dtype, _Dtype):
                        stack[-1].dtype = _NP_DTYPES.get(dtype.code, dtype.code)
            elif name == "POP":
                stack.pop()
            elif name == "POP_MARK":
                while stack.pop() is not _MARK:
                    pass
            elif name == "DUP":
                stack.append(stack[-1])
            else:
                return None
    except Exception:
        return None
    return None


def checkpoint_structure(data):
    """Inert reconstructed checkpoint structure, without unpickling.

    Returns the top-level dict, or None if the file is not a
    zip-format checkpoint with a readable data.pkl in the inert
    opcode subset.
    """
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        return None
    names = [n for n in archive.namelist() if n.endswith("data.pkl")]
    if not names:
        return None
    result = _simulate(archive.read(names[0]))
    return result if isinstance(result, dict) else None


def checkpoint_constants(data):
    """String/number constants in a .pt checkpoint, without unpickling."""
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        return None
    names = [n for n in archive.namelist() if n.endswith("data.pkl")]
    if not names:
        return None
    strings, numbers = set(), set()
    for _opcode, arg, _pos in pickletools.genops(archive.read(names[0])):
        if isinstance(arg, str):
            strings.add(arg)
        elif isinstance(arg, (int, float)):
            numbers.add(arg)
    return strings, numbers


def check_metadata(entry, data):
    """Compare manifest expected_metadata against the checkpoint.

    Returns a list of problem strings; empty means fully verified.
    Fields recorded as null in the manifest are reported as
    unverified, never silently treated as checked.
    """
    expected = entry.get("expected_metadata")
    if not expected:
        return ["no expected_metadata recorded in manifest"]
    scanned = checkpoint_constants(data)
    if scanned is None:
        return ["checkpoint is not a readable zip-format .pt file"]
    strings, numbers = scanned
    structure = checkpoint_structure(data)
    problems = []
    if structure is None:
        problems.append("checkpoint structure not reconstructable from "
                        "inert opcode subset; shape/dtype/class-order "
                        "checks unverified")
    for field in ("top_level_keys", "state_dict_keys"):
        wanted = expected.get(field)
        if wanted is None:
            problems.append(f"{field}: not recorded (null), unverified")
            continue
        missing = [v for v in wanted if v not in strings]
        if missing:
            problems.append(f"{field}: missing in checkpoint: {missing}")
    # Class list: exact order from the reconstructed structure.
    wanted_classes = expected.get("classes")
    if wanted_classes is None:
        problems.append("classes: not recorded (null), unverified")
    elif structure is not None:
        actual = structure.get("classes")
        if actual != wanted_classes:
            problems.append(
                f"classes: order/content mismatch: checkpoint {actual!r} "
                f"!= manifest {wanted_classes!r}")
    else:
        missing = [v for v in wanted_classes if v not in strings]
        if missing:
            problems.append(f"classes: missing in checkpoint: {missing}")
    # Tensor shapes and dtypes for state_dict entries and mean/std.
    wanted_tensors = expected.get("tensors")
    if wanted_tensors is None:
        problems.append("tensors: shapes/dtypes not recorded (null), unverified")
    elif structure is not None:
        state = structure.get("state_dict") or {}
        for key, spec in wanted_tensors.items():
            tensor = state.get(key, structure.get(key))
            if not isinstance(tensor, _Tensor):
                problems.append(f"tensor {key}: not found as tensor in checkpoint")
            elif tensor.shape != list(spec["shape"]) or tensor.dtype != spec["dtype"]:
                problems.append(
                    f"tensor {key}: shape/dtype {tensor.shape}/{tensor.dtype} "
                    f"!= manifest {spec['shape']}/{spec['dtype']}")
    for field in ("run", "stage", "provenance"):
        wanted = expected.get(field)
        if wanted is None:
            problems.append(f"{field}: not recorded (null), unverified")
        elif str(wanted) not in strings and wanted not in numbers:
            problems.append(f"{field}: {wanted!r} not found in checkpoint")
    seed = expected.get("seed")
    if seed is None:
        problems.append("seed: not recorded (null), unverified")
    elif seed not in numbers:
        problems.append(f"seed: {seed} not found in checkpoint")
    for field in ("mean", "std"):
        if field not in strings:
            problems.append(f"{field}: key missing in checkpoint")
        if expected.get(field) is None:
            problems.append(
                f"{field}: expected values not recorded (null), "
                "tensor values unverified")
    return problems


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    ok = True
    for entry in manifest:
        # Resolve the recorded path as recorded: a manifest pointing
        # into a different subdirectory must fail loudly, not be
        # silently reduced to a bare filename.
        encoded = REPO_ROOT / entry["encoded"]
        if not encoded.is_file():
            print(entry["file"], "MISSING encoded file", entry["encoded"])
            ok = False
            continue
        data = base64.b64decode(encoded.read_text(encoding="ascii"))
        digest = hashlib.sha256(data).hexdigest()
        match = digest == entry["sha256"] and len(data) == entry["bytes"]
        print(entry["file"], len(data), digest, "OK" if match else "MISMATCH")
        if not match:
            ok = False
            continue
        problems = check_metadata(entry, data)
        hard = [p for p in problems if "unverified" not in p]
        for problem in problems:
            print(" ", entry["file"], "metadata:", problem)
        if hard:
            ok = False
            continue
        (ROOT / entry["file"]).write_bytes(data)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
