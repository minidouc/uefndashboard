# `/Verse.org/Native`

- **Import**: `using { /Verse.org/Native }`
- **Source digest**: `Verse.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 2

## Types & Declarations

- `class` **`ignore_constructor_access_specifier`** (line 2104)
- `class` **`import_as_attribute`** (line 2111)

## Verse Digest Definition

```verse
# Verse path: /Verse.org
# Module import path: /Verse.org/Native
Native<public> := module:
    @attribscope_class
    ignore_constructor_access_specifier<epic_internal> := class<computes>(attribute):

    @attribscope_class
    @attribscope_struct
    @attribscope_enum
    @attribscope_interface
    @attribscope_module
    import_as_attribute<epic_internal> := class<computes><internal>(attribute):

    import_as<constructor><epic_internal>(ImportName:string)<computes>:import_as_attribute = external {}
```
