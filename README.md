```bash
git clone https://github.com/RazerM/coverage-v7-xml-source-issue.git
uv run nox
```

The above command generates the following files in the `reports/` directory.

`coverage-v6.xml`: ✅

Configuration: [`coverage-v6.toml`](https://github.com/RazerM/coverage-v7-xml-source-issue/blob/main/coverage-v6.toml)

```xml
    <sources>
        <source>/coverage-v7-xml-source-issue</source>
        <source>/coverage-v7-xml-source-issue/tests</source>
    </sources>
    ...
    <class name="test_mypkg.py" filename="test_mypkg.py" complexity="0" line-rate="1" branch-rate="0">
    <class name="__init__.py" filename="src/mypkg/__init__.py" complexity="0" line-rate="1" branch-rate="0">
```

`coverage-v6-rel.xml`: ✅

Configuration: [`coverage-v6-rel.toml`](https://github.com/RazerM/coverage-v7-xml-source-issue/blob/main/coverage-v6-rel.toml)

```xml
    <sources>
        <source>/coverage-v7-xml-source-issue</source>
        <source>tests/</source>
    </sources>
    ...
    <class name="test_mypkg.py" filename="test_mypkg.py" complexity="0" line-rate="1" branch-rate="0">
    <class name="__init__.py" filename="src/mypkg/__init__.py" complexity="0" line-rate="1" branch-rate="0">
```

`coverage-v7.xml`: ✅

Configuration: [`coverage-v7.toml`](https://github.com/RazerM/coverage-v7-xml-source-issue/blob/main/coverage-v7.toml)

```xml
    <sources>
        <source>/coverage-v7-xml-source-issue</source>
        <source>/coverage-v7-xml-source-issue/tests</source>
    </sources>
    ...
    <class name="test_mypkg.py" filename="test_mypkg.py" complexity="0" line-rate="1" branch-rate="0">
    <class name="__init__.py" filename="src/mypkg/__init__.py" complexity="0" line-rate="1" branch-rate="0">
```

`coverage-v7-rel.xml`: ⚠️ empty `<source>` tag

Configuration: [`coverage-v7-rel.toml`](https://github.com/RazerM/coverage-v7-xml-source-issue/blob/main/coverage-v7-rel.toml)

```xml
    <sources>
        <source></source>
        <source>tests</source>
    </sources>
    ...
    <class name="test_mypkg.py" filename="test_mypkg.py" complexity="0" line-rate="1" branch-rate="0">
    <class name="__init__.py" filename="src/mypkg/__init__.py" complexity="0" line-rate="1" branch-rate="0">
```

`coverage-v7-source_pkgs.xml`:

Configuration: [`coverage-v7-source_pkgs.toml`](https://github.com/RazerM/coverage-v7-xml-source-issue/blob/main/coverage-v7-source_pkgs.toml)

At first glance this looks wrong, but actually the `tests/test_mypkg.py` tag includes the `tests/` directory. I'm not sure if this is intended.

```xml
    <sources>
        <source>/coverage-v7-xml-source-issue</source>
    </sources>
    ...
    <class name="__init__.py" filename="src/mypkg/__init__.py" complexity="0" line-rate="1" branch-rate="0">
    <class name="test_mypkg.py" filename="tests/test_mypkg.py" complexity="0" line-rate="1" branch-rate="0">
```

`coverage-v7-source_pkgs-rel.xml`: ⚠️ empty `<source>` tag

Configuration: [`coverage-v7-source_pkgs-rel.toml`](https://github.com/RazerM/coverage-v7-xml-source-issue/blob/main/coverage-v7-source_pkgs-rel.toml)

```xml
    <sources>
        <source></source>
    </sources>
    ...
    <class name="__init__.py" filename="src/mypkg/__init__.py" complexity="0" line-rate="1" branch-rate="0">
    <class name="test_mypkg.py" filename="tests/test_mypkg.py" complexity="0" line-rate="1" branch-rate="0">
```
