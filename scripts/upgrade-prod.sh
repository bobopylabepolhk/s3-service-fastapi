#!/bin/sh -e

mv .env tmp && mv .env.prod .env && mv tmp .env.prod

alembic upgrade head

mv .env tmp && mv .env.prod .env && mv tmp .env.prod
