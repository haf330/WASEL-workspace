# Edit the workflow without code

Select **Edit workflow** in the local web interface. To start it again on this Mac, double-click **Open Workflow Editor.command** in this folder. Keep its terminal window open while using Save to project.

## Change the content

- **Page text** edits the overview title, introduction, agent label and notes.
- Each stage has Edit, Up, Down and Remove controls. **Add stage** creates another stage.
- Each step has Edit, Up, Down and Remove controls. **Add step** creates a step in that stage. The step editor can move it to another stage, add decision paths, change return links or connect a WASEL scope.
- **Edit scope** changes the trigger, investigation, actions, waits, access lists, limits and example. **Diagram elements** lets you show/hide standard elements, rename their headings and add or remove capabilities.
- **Manage scopes** includes disconnected scopes. Disconnecting a scope preserves its definition; removing it there removes its connections too.
- **Undo / Redo** reverses edits made in the current session. Deletion removes links to the deleted element, rather than leaving broken links.

## Keep changes

Changes first save as a **browser draft** on this browser and local address. A draft is not a project-file save or a shared copy.

**Save to project** updates `workflow-data.js`. The local editor keeps the preceding version in `.history/`. A page with an outdated project version cannot overwrite a newer save. Edits made while a save is in progress remain a draft until saved again.

**Download HTML** exports a single portable file containing the current workflow, styles, logo, diagrams and editor. It works offline and can export further edited copies. Project saving is available through the local editor server, not from a standalone downloaded file.

**Export backup / Import backup** transfers an editable JSON backup. Import validates the data and its links before replacing the draft; the import can be undone. No code editing is needed.

Finish editing hides the controls for presentation. These controls change the workflow document only. They do not connect to or modify Talabetak’s operational system.

## Meeting notes

Every workflow step has a small **Notes** button, including outside edit mode. Open it to write your meeting questions. **Save notes** keeps the text and closes the panel; **Close**, **Cancel**, or Escape closes it without applying changes. A dot marks steps with saved notes. The note text stays hidden until you reopen the panel. Clear the text and save to remove a note.

With the local editor server, Save notes also saves the current workflow draft to the project file. If project saving is unavailable or fails, the browser draft keeps the notes and a message explains how to keep a portable copy or retry. Notes are part of JSON backups and downloaded HTML. They are hidden in the interface, not protected by a password; anyone with the exported file can open them.
