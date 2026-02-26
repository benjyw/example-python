# Copyright 2020 Pants project contributors.
# Licensed under the Apache License, Version 2.0 (see LICENSE).

# A macro that turns every entry in this directory's requirements.txt into a
# `python_requirement_library` target. Refer to
# https://www.pantsbuild.org/docs/python-third-party-dependencies.
python_requirements(name="reqs")

# Treat the fork's sources as opaque files, so Pants
# doesn't try to grok or build them itself.
resources(name="colors-fork-srcs", sources=["colors/**/*"])

# Represents the fork as a local distribution, which Pants
# will build (via its setup.py) prior to local use (e.g.,
# `run`, `test` etc.)
python_distribution(
    name="colors-fork",
    generate_setup=False,
    provides=python_artifact(
        name="ansicolors",
        # NB: If building dists of your own code, this must
        # be the same as the external version you want those
        # dists to declare a "Requires-Dist" dependency on.
        version="1.1.8",
    ),
    dependencies=[":colors-fork-srcs"]
)
