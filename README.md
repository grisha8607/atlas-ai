# Atlas AI
Ask a question about a folder of Markdown project notes. A local Qwen planner selects task extraction, date detection, risk detection or keyword search. A second call summarizes selected lines. Atlas verifies citation IDs and displays the source lines so a reviewer can check the claims.

With Python 3.11 run `python atlas.py notes "What can block release?" --offline` to inspect evidence without a model. For model mode start Ollama, run `ollama pull qwen2.5:3b` and omit --offline. Run `python -m unittest` for offline tests.

Runs, evidence excerpts and the preceding goal are stored locally in atlas.sqlite. Use only notes you are authorized to process. No shell tools or file editing. The scan covers up to 50 top-level Markdown files under 200 KB each, with 240 characters per line. A valid citation ID does not guarantee a correct interpretation.
