# DR Pet Needs

A script mod for The Sims 4 (Cats & Dogs). It adds a "Fufill Needs" pie menu on cats and dogs that refills
hunger, hygiene, energy, bladder, affection, play, bowel or all of them, and shows the current values.
The same actions are available as `dr.refill_*` and `dr.display_stats` cheat commands.

Last worked on in 2019. The code that adds the menu to pets was rewritten for this release and has not
been tested in the game. Nothing here has been tested against current game versions.

## Build and install

Needs Python 3.7 (the version the game's scripts used) to build and Node.js to copy the mod.

In `src/dr_pet_needs/Scripts`:

```
python -m compileall -b dr_pet_needs.py
python -m zipfile -c dr_pet_needs.ts4script dr_pet_needs.pyc
```

Then from the repository root:

```
npm install
npm run copytosims   # replaces <Mods>/dr_pet_needs with src/dr_pet_needs
```

`SIMS4_MODS_DIR` overrides the Mods folder (default `<home>/Documents/Electronic Arts/The Sims 4/Mods`).

Enable script mods in the game options.

## Decompiled game code (optional, editor autocomplete only)

The build does not need it, and it is EA's code, so it is not in this repository. To regenerate it, extract
the `.pyc` files from `base.zip`, `core.zip` and `simulation.zip` in `<game install>/Data/Simulation/Gameplay`
and run a Python 3.7 decompiler over them into `decompiled/` (ignored by git). Community tools:
[Scumbumbo's decompiler front-end](https://modthesims.info/showthread.php?t=620210) and
[unpyc37](http://sims4studio.com/thread/15283/python-decompiler-unpyc37). Neither is included here.

Not affiliated with or endorsed by Electronic Arts.

## License

MIT, see `LICENSE`.
