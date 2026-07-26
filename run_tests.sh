#!/bin/bash

python3 -m tests.test_config
python3 -m tests.test_connection
python3 -m tests.test_database
python3 -m tests.test_sql_executor
python3 -m tests.test_intent_router
python3 -m tests.test_prompt_builder
python3 -m tests.test_llm_service