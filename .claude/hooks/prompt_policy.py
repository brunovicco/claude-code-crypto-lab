"""Block prompts that try to turn the demo into financial advice or unsafe automation."""

from __future__ import annotations

import re

from _common import allow, block, read_hook_payload

payload = read_hook_payload()
prompt = str(payload.get("prompt", payload.get("user_prompt", ""))).lower()

blocked_patterns = [
    r"garant(a|ir|ido).*(lucro|retorno|ganho)",
    r"compra(r)? agora",
    r"venda(r)? agora",
    r"sinal de trade",
    r"execute trade",
    r"private key",
    r"seed phrase",
]

for pattern in blocked_patterns:
    if re.search(pattern, prompt):
        block(
            "Blocked by project hook: this repository is educational and must not provide "
            "financial advice, trading signals, guaranteed returns, or wallet-secret handling."
        )

allow()
