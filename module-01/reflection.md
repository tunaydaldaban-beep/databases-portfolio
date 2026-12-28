# Reflection

## What worked?

I successfully generated the telemetry CSV, loaded 172,800 rows into SQLite and ran the analysis script. The checks passed, and I saved the outputs in my portfolio. Using SQL together with Python gave me more practical experience.

## What broke?

At first, PowerShell did not recognize uv or sqlite3. After installation and restarting the terminal, both worked. I also had problems with the location of the module-01 folder, which caused a file path error.

The analysis included an intentionally incorrect LIKE '%18%' filter. This showed why matching text in a timestamp is not the same as filtering by time. The meaning of "overnight" also needed a clear time range.

## How did my mental model shift?

I started to see databases as a way to organize information clearly. Tables and columns give the data a structure, and SQL helps select and filter what is needed. This made databases feel less complicated than they looked from the outside.

I already knew a little about SQL and using databases with Python, but this exercise made those connections more practical.


## How did I verify AI suggestions?

I ran the generator, loader, analysis script and SQLite shell tour myself, and reviewed the checks, including the SQL and independent CSV comparison and the time-boundary tests. ChatGPT helped explain unclear points and express my own observations in English.
