"""End-to-end smoke test: one generation + one embedding through the configured
provider, printing the token/latency usage that cost instrumentation will record.

    uv run quire-smoke
"""

from __future__ import annotations

import asyncio

from quire.providers import get_provider


async def main() -> None:
    provider = get_provider()
    try:
        gen = await provider.complete("「蔵書QA」を一文で説明して。")
        u = gen.usage
        tok_s = (
            (u.output_tokens / u.eval_seconds)
            if u.output_tokens and u.eval_seconds
            else None
        )
        print(f"[generate] model={gen.model}")
        print(f"  answer: {gen.text.strip()}")
        print(
            f"  prompt_tokens={u.prompt_tokens} output_tokens={u.output_tokens} "
            f"total={u.total_seconds:.2f}s"
            + (f" ({tok_s:.1f} tok/s)" if tok_s else "")
        )

        emb = await provider.embed(["これは埋め込みのテストです"])
        print(f"[embed] model={emb.model} dim={emb.dim} head={[round(x, 4) for x in emb.vectors[0][:3]]}")
    finally:
        await provider.aclose()


def run() -> None:
    asyncio.run(main())


if __name__ == "__main__":
    run()
