#!/bin/bash
python3 -c "import src.database as d; d.init_db()"
python3 src/app.py
