import asyncio
import sys

from helpdesk.agent import ask

if len(sys.argv) < 2:
    sys.exit('usage: python -m helpdesk "your question"')
print(asyncio.run(ask(" ".join(sys.argv[1:]))))
