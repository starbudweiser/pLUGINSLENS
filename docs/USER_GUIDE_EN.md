# pLUGINSLENS: user guide

pLUGINSLENS reads, compares and edits Skyrim plugins (`.esp`, `.esm`, `.esl`) on a Mac, with no game installed. It needs macOS 15 or later on Apple Silicon.

It does not replace xEdit for heavy work. It is meant for everyday checks and small fixes.

![The record sheet](img/fiche-en.png)

## Opening plugins

Drop one or more files on the window, click **Open plugins** or press ⌘O. Two files with the same name cannot be open together.

## Finding your way around

- The tree on the left arranges the records of each plugin by group. ⌘T shows or hides it.
- Search (press `/`) takes an exact type (`WEAP`), part of an EditorID or digits of a FormID. It shows up to 300 results.
- The sort menu offers file order, EditorID or FormID.
- The **Groups** field limits the tree to the types you list, separated by commas.
- **Recently viewed** keeps the last 15 records. **Pin** adds a record to the **Pinned** section.

## Editing a record

- Edit the FormID and flags in hexadecimal. Checkboxes set the common flags.
- Edit each subrecord as text or hexadecimal. Invalid input turns red and is not applied.
- On a 4-byte field, **Choose…** writes the FormID of a record from any open plugin.
- **Add a subrecord** asks for a four-character type. **Remove** takes a subrecord out.
- **Clone** makes a copy with a free FormID. **Delete** (or ⌫ in the tree) asks first.
- A record that has keywords shows their list: remove some, add one or drag a KYWD from the tree.
- A global variable has a type (Short, Long, Float) and a value.

### Masters

A reference to a record from another plugin may need a new master. The app offers to add it only to plugins made of FormLists, and refuses circular dependencies. For other plugins, add the master in xEdit and reopen the file.

## FormLists

![The FormList editor](img/formlist-en.png)

- Drag records from the tree, including from another open plugin. ⌘ or ⇧ selects several rows.
- **Import…** reads one EditorID or 8-digit hexadecimal FormID per line. Lines starting with `#` are ignored.
- **Export…** gives you the list as text.
- Sort by name or FormID, remove duplicates or broken entries, move entries one at a time.
- **Edit → New FormList…** creates one in the active plugin.

## Copying and pasting records

The **Edit** menu has commands to copy and paste records. Within one plugin, every type can be pasted. Between plugins, only FormLists can. The contents of cells cannot be copied.

## Comparing and checking

![Side by side comparison](img/cote-en.png)

- **Tools → Compare two records…**: fields that differ have a red background. Drag a field's ⠿ handle to the other side to copy it.
- **Tools → Compare two plugins…** matches records by type and EditorID. Records without an EditorID are not compared properly. Each section shows up to 200 lines.
- **Where is it used?** looks for 4-byte fields equal to the FormID. It can be wrong both ways.
- **Tools → Duplicates…**, **Statistics…** and **Change log…** (current session).

## Saving, undo, lock

**File → Save a copy…** (⌘S) suggests the original name. If you keep that name in the original folder, macOS asks whether to replace the file: change the name or folder to keep the original.

Compressed records are written uncompressed, and the record count in the header is recalculated.

⌘Z undoes, ⇧⌘Z or ⌘Y redoes, up to 50 steps per plugin. **Lock**, in the tree, prevents any change to a plugin.

## Sessions and workspaces

With **File → Remember plugins between sessions** (on by default), the app keeps a copy of each open plugin, changes included, in `~/Library/Application Support/PluginLens/session` and reopens it at launch. Undo history is not kept. Closing a plugin deletes its copy. With the option off, the app asks before quitting with unsaved changes.

A workspace stores the names of the open plugins. Loading it closes the others. A plugin you closed since must be reopened by hand; the app lists them.

## Language and updates

The **Language** menu offers Automatic, English, French, Spanish and Italian.

The app looks for a new version on GitHub once a day. It offers **Install and relaunch**, **Later** or **Skip this version**, and installs nothing until you click. The app menu can also check on demand.

## License and support

MIT license, no warranty. Help: [Skyrim Mac Toolkit Discord](https://discord.gg/jRS4rvynx6). Bugs: [GitHub Issues](https://github.com/starbudweiser/pLUGINSLENS/issues). [♥ Support the project](https://github.com/sponsors/starbudweiser).
