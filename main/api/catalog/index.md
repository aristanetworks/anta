## AntaCatalog

```
AntaCatalog(tests: list[AntaTestDefinition] | None = None, filename: str | Path | None = None)
```

Class representing an ANTA Catalog.

It can be instantiated using its constructor or one of the static methods: `parse()`, `from_list()` or `from_dict()`

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tests` | `list[AntaTestDefinition] \| None` | A list of AntaTestDefinition instances. | `None` |
| `filename` | `str \| Path \| None` | The path from which the catalog is loaded. | `None` |

### filename (property)

```
filename: Path | None
```

Path of the file used to create this AntaCatalog instance.

### tests (property, writable)

```
tests: list[AntaTestDefinition]
```

List of AntaTestDefinition in this catalog.

### build\_indexes

```
build_indexes(filtered_tests: set[str] | None = None) -> None
```

Indexes tests by their tags for quick access during filtering operations.

If a `filtered_tests` set is provided, only the tests in this set will be indexed.

This method populates the tag\_to\_tests attribute, which is a dictionary mapping tags to sets of tests.

Once the indexes are built, the `indexes_built` attribute is set to True.

### clear\_indexes

```
clear_indexes() -> None
```

Clear this AntaCatalog instance indexes.

### dump

```
dump() -> AntaCatalogFile
```

Return an AntaCatalogFile instance from this AntaCatalog instance.

Returns:

| Type | Description |
| --- | --- |
| `AntaCatalogFile` | An AntaCatalogFile instance containing tests of this AntaCatalog instance. |

### from\_dict (staticmethod)

```
from_dict(data: RawCatalogInput, filename: str | Path | None = None) -> AntaCatalog
```

Create an AntaCatalog instance from a dictionary data structure.

See RawCatalogInput type alias for details. It is the data structure returned by `yaml.load()` function of a valid YAML Test Catalog file.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `data` | `RawCatalogInput` | Python dictionary used to instantiate the AntaCatalog instance. | *required* |
| `filename` | `str \| Path \| None` | value to be set as AntaCatalog instance attribute | `None` |

Returns:

| Type | Description |
| --- | --- |
| `AntaCatalog` | An AntaCatalog populated with the ‘data’ dictionary content. |

### from\_list (staticmethod)

```
from_list(data: ListAntaTestTuples) -> AntaCatalog
```

Create an AntaCatalog instance from a list data structure.

See ListAntaTestTuples type alias for details.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `data` | `ListAntaTestTuples` | Python list used to instantiate the AntaCatalog instance. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AntaCatalog` | An AntaCatalog populated with the ‘data’ list content. |

### get\_tests\_by\_tags

```
get_tests_by_tags(tags: set[str], *, strict: bool = False) -> set[AntaTestDefinition]
```

Return all tests that match a given set of tags, according to the specified strictness.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tags` | `set[str]` | The tags to filter tests by. If empty, return all tests without tags. | *required* |
| `strict` | `bool` | If True, returns only tests that contain all specified tags (intersection). If False, returns tests that contain any of the specified tags (union). | `False` |

Returns:

| Type | Description |
| --- | --- |
| `set[AntaTestDefinition]` | A set of tests that match the given tags. |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | If the indexes have not been built prior to method call. |

### merge (deprecated)

```
merge(catalog: AntaCatalog) -> AntaCatalog
```

> [!CAUTION]
>
> **Deprecated**
>
> This method is deprecated, use `AntaCatalogs.merge_catalogs` class method instead. This will be removed in ANTA v2.0.0.

Merge two AntaCatalog instances.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `catalog` | `AntaCatalog` | AntaCatalog instance to merge to this instance. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AntaCatalog` | A new AntaCatalog instance containing the tests of the two instances. |

### merge\_catalogs (classmethod)

```
merge_catalogs(catalogs: list[AntaCatalog]) -> AntaCatalog
```

Merge multiple AntaCatalog instances.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `catalogs` | `list[AntaCatalog]` | A list of AntaCatalog instances to merge. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AntaCatalog` | A new AntaCatalog instance containing the tests of all the input catalogs. |

### parse (staticmethod)

```
parse(filename: str | Path, file_format: Literal['yaml', 'json'] = 'yaml') -> AntaCatalog
```

Create an AntaCatalog instance from a test catalog file.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `filename` | `str \| Path` | Path to test catalog YAML or JSON file. | *required* |
| `file_format` | `Literal['yaml', 'json']` | Format of the file, either ‘yaml’ or ‘json’. | `'yaml'` |

Returns:

| Type | Description |
| --- | --- |
| `AntaCatalog` | An AntaCatalog populated with the file content. |

## AntaTestDefinition

```
AntaTestDefinition(**data: type[AntaTest] | Input | dict[str, Any] | None)
```

Bases: `BaseModel`

Define a test with its associated inputs.

Attributes:

| Name | Type | Description |
| --- | --- | --- |
| `test` | `type[AntaTest]` | An AntaTest concrete subclass. |
| `inputs` | `Input` | The associated AntaTest.Input subclass instance. |

[https://docs.pydantic.dev/2.0/usage/validators/\#using-validation-context-with-basemodel-initialization](<https://docs.pydantic.dev/2.0/usage/validators/#using-validation-context-with-basemodel-initialization>).

### check\_inputs

```
check_inputs() -> Self
```

Check the `inputs` field typing.

The `inputs` class attribute needs to be an instance of the AntaTest.Input subclass defined in the class `test`.

### instantiate\_inputs (classmethod)

```
instantiate_inputs(data: Input | dict[str, Any] | None, info: ValidationInfo) -> Input
```

Ensure the test inputs can be instantiated and thus are valid.

If the test has no inputs, allow the user to omit providing the `inputs` field. If the test has inputs, allow the user to provide a valid dictionary of the input fields. This model validator will instantiate an Input class from the `test` class field.

### serialize\_model

```
serialize_model() -> dict[str, Input]
```

Serialize the AntaTestDefinition model.

The dictionary representing the model will be look like:

```
<AntaTest subclass name>:
        <AntaTest.Input compliant dictionary>
```

Returns:

| Type | Description |
| --- | --- |
| `dict` | A dictionary representing the model. |

## AntaCatalogFile

Bases: `RootModel[dict[ImportString[Any], list[AntaTestDefinition]]]`

Represents an ANTA Test Catalog File.

> [!NOTE]
>
> **Example**
>
> A valid test catalog file must have the following structure:
>
> ```
> <Python module>:
>     - <AntaTest subclass>:
>         <AntaTest.Input compliant dictionary>
> ```

### check\_tests (classmethod)

```
check_tests(data: Any) -> Any
```

Allow the user to provide a Python data structure that only has string values.

This validator will try to flatten and import Python modules, check if the tests classes are actually defined in their respective Python module and instantiate Input instances with provided value to validate test inputs.

### flatten\_modules (staticmethod)

```
flatten_modules(data: dict[str, Any], package: str | None = None) -> dict[ModuleType, list[Any]]
```

Allow the user to provide a data structure with nested Python modules.

> [!NOTE]
>
> **Example**
>
> ```
> anta.tests.routing:
>   generic:
>     - <AntaTestDefinition>
>   bgp:
>     - <AntaTestDefinition>
> ```
>
> `anta.tests.routing.generic` and `anta.tests.routing.bgp` are importable Python modules.

### serialize\_model

```
serialize_model() -> dict[str, list[dict[str, Any]]]
```

Return a JSON-serializable dictionary from this model.

### to\_json

```
to_json() -> str
```

Return a JSON representation string of this model.

Returns:

| Type | Description |
| --- | --- |
| `str` | The JSON representation string of this model. |

### yaml

```
yaml() -> str
```

Return a YAML representation string of this model.

Returns:

| Type | Description |
| --- | --- |
| `str` | The YAML representation string of this model. |
