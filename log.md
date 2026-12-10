Virtual environment: it keeps projects separate, so Project A can use pydantic v1 while Project B uses v2 without them clashing.
.env and GitHub: Bots scan GitHub for leaked keys within minutes.
Type hints vs pydantic: type hints only describe what type a value should be, and Python doesn't check them. Pydantic actually enforces them at runtime, converting values when it safely can and raising an error when it can't.
Why FDEs validate: Real customer data is messy, so you catch bad data at the door before it breaks your app or gives wrong answers.