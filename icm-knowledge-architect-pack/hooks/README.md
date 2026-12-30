# Hooks

This pack ships no native hook definitions and no hook scripts. APM copies hook commands verbatim and never deploys the scripts they call, so nothing here is installed as a native hook. The checks this pack relies on — the walk test, claim checks against sources, and the migration gates — run as agent steps inside the Skills, not as hooks.
