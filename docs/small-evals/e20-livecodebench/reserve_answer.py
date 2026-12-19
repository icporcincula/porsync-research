"""Offline Qwen4 request profile for a separate run. Never resumes an existing checkpoint."""
from copy import deepcopy


def reserve_answer(server_args, request):
    """Return revised copies. Require the original cap and sufficient context."""
    args = list(server_args)
    body = deepcopy(request)
    if args.count("--answer-room") != 1 or args.count("--max-context") != 1:
        raise ValueError("require exactly one answer-room and context option")
    if int(args[args.index("--max-context") + 1]) != 40960 or body.get("max_tokens") != 32768:
        raise ValueError("unexpected context or output limit")
    if {"thinking", "thinking_budget_tokens", "reasoning_budget"} & body.keys():
        raise ValueError("ambiguous thinking configuration")
    if body.get("reasoning_effort") != "high" or body.get("reasoning_budget_tokens", 0) != 0:
        raise ValueError("unexpected reasoning settings")
    body.pop("reasoning_budget_tokens", None)
    args[args.index("--answer-room") + 1] = "8192"
    return args, body


def replay_reference(server_args, request):
    """Diagnostic profile only. Use a fresh server and replay requests serially."""
    args, body = reserve_answer(server_args, request)
    if any(x.split("=")[0] in {"--reproducible", "--adapt-swaps", "--peer-adapt-swaps"}
           for x in args):
        raise ValueError("start from an unmodified server command")
    for option, value in [("--kv", "int8"), ("--max-running", "1"), ("--ple-io", "direct")]:
        if args.count(option) != 1 or args[args.index(option) + 1] != value:
            raise ValueError(f"expected {option} {value}")
    if "--spec" in args:
        if args.count("--spec") != 1:
            raise ValueError("ambiguous drafting setting")
        args[args.index("--spec") + 1] = "0"
    else:
        args.extend(["--spec", "0"])
    args.extend(["--reproducible", "--adapt-swaps", "0", "--peer-adapt-swaps", "0"])
    return args, body
