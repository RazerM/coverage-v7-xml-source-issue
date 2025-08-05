import nox

nox.options.reuse_existing_virtualenvs = True
nox.options.default_venv_backend = "uv"


@nox.session
@nox.parametrize(
    "config",
    [
        "coverage-v6",
        "coverage-v6-rel",
        "coverage-v7",
        "coverage-v7-rel",
        "coverage-v7-source_pkgs",
        "coverage-v7-source_pkgs-rel",
    ],
)
def tests(session: nox.Session, config: str) -> None:
    _, version_tag, *_ = config.split("-")
    session.run_install(
        "uv",
        "sync",
        f"--group=coverage-{version_tag}",
        f"--python={session.virtualenv.location}",
        env={"UV_PROJECT_ENVIRONMENT": session.virtualenv.location},
    )

    config_args = ["--rcfile", f"{config}.toml"]
    session.run("coverage", "run", *config_args, "-m", "pytest")
    session.run("coverage", "xml", *config_args)
