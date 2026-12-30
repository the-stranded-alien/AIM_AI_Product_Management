# Launch pack instructions

Everything in `pack/` is a decision by a person. Help to write it, question it and check it, and never invent a measurement. Keep the 30 cases, the replies, the launch criterion and its date fixed while you compare versions. Never put names, orders or tickets of real customers into any file. Never change a threshold to make a result pass. A sentence in a prompt is not a control. Run `python -m launchpack.report` and `python -m unittest discover -s tests` before you hand anything in. Both work offline.
