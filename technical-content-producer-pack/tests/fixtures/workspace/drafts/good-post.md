---
title: Tag your resources before the bill arrives
date: 2026-12-18
---

Every month someone asks why the shared subscription costs more than last month. The answer usually sits in resources nobody tagged, so nobody owns them and nobody turns them off. This post shows a small habit that fixes that for a team of any size.

## The habit

Pick three tags and require them when a resource is created: the owner, the environment and the cost center. Keep the list short so people actually use it, and write the allowed values down where the team already looks.

```bash
az tag create --resource-id /subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-app-prod-01 --tags owner=platform env=prod
```

## Checking it

Run a weekly report of resources missing any of the three tags and send it to the owners of the parent resource group. Treat a missing tag as a small bug, not a crime, and fix it in the next sprint.

## TL;DR

Three required tags, a weekly report and a habit of fixing gaps quickly keep the bill explainable.
