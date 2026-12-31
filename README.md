# Hydro log updates

The Update button in Hydro log reads this repository. `latest.json` names the newest version, and `versions/` holds the files of each one.

To add a version, run `publish.py`, then commit and push to `main`.

`themes/` holds the pictures of the scene themes. The app fetches one when its theme is first used and checks it against a fixed sum, so never change or remove a file here: a new picture gets a new name.
