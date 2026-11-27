#!/bin/sh -e

mv .env tmp && mv .env.stage .env && mv tmp .env.stage

alembic upgrade head

mv .env tmp && mv .env.stage .env && mv tmp .env.stage
