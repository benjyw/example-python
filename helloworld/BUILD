# Copyright 2020 Pants project contributors.
# Licensed under the Apache License, Version 2.0 (see LICENSE).

# This target sets the metadata for all the Python non-test files in this directory.
python_sources(
    name="lib",
    # Force an explicit dep on the local fork of colors. Note that a dep will
    # also be inferred on the external version from requirements.txt (since
    # pants doesn't know what's inside the local dist).
    # However in local runs the local version will be preferred while
    # a packaged PEX or dist will use the external version.
    dependencies=["//:colors-fork",],
)

# This target allows us to bundle our app into a PEX binary file via
#  `pants package`. We can also run it with `pants run`. See
#  https://www.pantsbuild.org/docs/python-package-goal and
#  https://www.pantsbuild.org/docs/python-run-goal.
pex_binary(
    name="pex_binary",
    entry_point="main.py",
    dependencies=[":lib", "!!//:colors-fork"],
)

# TODO: The !! for some reason doesn't prevent a "Requires-Dist" on
# the fork's local "provides=" version, as well as on the external version.
# The workaround is to ensure those are the same, and they will be deduped
# into a single requirement.
python_distribution(
    name="dist",
    provides=python_artifact(name="helloworld", version="0.0.1"),
    dependencies=[":lib", "!!//:colors-fork"],
)
