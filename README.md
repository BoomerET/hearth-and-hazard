# Hearth and Hazard: Inns for GURPS

<p align="center">
  <img
    src="[examples/certified-95.9-ai.png](https://github.com/user-attachments/assets/61ae4506-5ea6-4f05-bb95-62b8704830b3)"
    alt="Certified 95.9% AI"
    width="200"
  />
</p>

A Foundry VTT module with 100 inns, taverns and lodgings for GURPS Fourth Edition, Dungeon Fantasy style.  This is version 1.0.0.

- **Hearth and Hazard: Inns** has a Start Here folder (How to Use and the Quick-Pick Table) and five folders of 20 inns each: Town and City, Road and River, Wilderness, Dungeon-Side, and Strange and Exotic.
- **Hearth and Hazard: Roll Tables** has one 1d20 table for each group.  Each result links to its inn.

## Install

In Foundry's setup screen, go to Add-on Modules, click Install Module, and paste this into the Manifest URL box:

```
https://github.com/BoomerET/hearth-and-hazard/releases/latest/download/module.json
```

Then enable the module in your world under Manage Modules.  Foundry's Update button picks up new releases.

Secrets are Foundry secret blocks.  Players never see them, and the GM can reveal one from the page's edit view.  Players can't open the compendiums.  Import an entry into the world to share it.

## Rebuilding the compendiums

The editable source is in `src/inns` and `src/tables` (one JSON file per document).  The `tools` folder has the Python generator and the inn data files used to make them.

```
python3 tools/gen.py .
```

Commit and push the changes, then publish a new release on GitHub with a version tag such as `v1.1.0`.  GitHub Actions packs the compendiums and attaches the module files to the release, and Foundry offers the update.
