# Field guide

Two files describe each mod: `catalog/mods/<id>.yaml` holds the facts and `research/mods/<id>.yaml` holds the evidence.

## Claims

Almost every fact is a claim:

```yaml
minecraft: { value: ["1.2.5"], confidence: confirmed, direct: [B1, T1], indirect: [F1], note: "optional" }
```

`direct` lists sources that state the fact. `indirect` lists sources that only suggest it. The codes point to `sources` in the research file.

| Confidence | Rule checked by `validate` |
| --- | --- |
| confirmed | At least one direct primary source, or two independent direct sources from the period or later curated ones |
| probable | Some evidence, short of confirmed |
| conflicting | At least two `alternatives`, each saying where it came from |
| unknown | Value is empty |

| Reliability | Meaning |
| --- | --- |
| primary | The file's contents, or the author's own page |
| archived-primary | A capture of the author's page |
| contemporary | Someone else, at the time |
| curated | A later archive, wiki or project page |
| repost | Copied text or a mirror |
| collection | File name, folder or stored date. Never counts as direct evidence |

Reliability describes the source; confidence describes the claim. Sources that share a `group` count once.

`validate` checks that evidence exists and has the right type. It cannot judge whether a source was read correctly, so a person still needs to.

## Releases

Each release has its own Minecraft version, loader, requirements, install method, terms and research status. Nothing is copied down from the mod or across from another release. Mod-level `licensing.applies_to` says when terms belong to other releases.

## Compatibility

Default IDs and included Minecraft classes stay in the inventory and are not retyped in the record. `conflicts` in a record holds only reports from the time or from actually running the mod:

| Basis | Meaning |
| --- | --- |
| static-potential | Worked out by the tool from the files |
| historically-documented | Reported at the time |
| runtime-confirmed | Seen by running it |

## Files

`comparison` records what another archive holds, when it was checked and its hash. `distribution.archive` is `included` for every file unless a removal request was upheld (`withdrawn`). `distribution.state` tracks publication and starts at `awaiting-approval`.
