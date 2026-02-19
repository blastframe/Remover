import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


def find_matching_directories(root_dir, folder_name):
    if not root_dir or not folder_name:
        return []

    if not os.path.isdir(root_dir):
        return []

    matches = []
    for current_root, dirs, _ in os.walk(root_dir):
        for directory in dirs:
            if directory == folder_name:
                matches.append(os.path.join(current_root, directory))
    return matches


def delete_matching_directories(directory_paths):
    deleted_count = 0
    failures = []

    for folder_path in directory_paths:
        try:
            shutil.rmtree(folder_path)
            deleted_count += 1
        except Exception as error:
            failures.append((folder_path, str(error)))

    return deleted_count, failures


class RemoverApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Remover")
        self.geometry("980x620")
        self.minsize(760, 500)

        self.root_folder_var = tk.StringVar()
        self.folder_name_var = tk.StringVar()
        self.status_var = tk.StringVar(
            value="Choose a root folder and enter a folder name."
        )
        self.preview_paths = []

        self._build_ui()
        self._bind_events()
        self._update_preview()

    def _build_ui(self):
        root = ttk.Frame(self, padding=14)
        root.pack(fill=tk.BOTH, expand=True)

        title = ttk.Label(root, text="Remover", font=("TkDefaultFont", 16, "bold"))
        title.pack(anchor=tk.W)

        subtitle = ttk.Label(
            root,
            text="Remove all directories whose name exactly matches the specified folder name.",
        )
        subtitle.pack(anchor=tk.W, pady=(4, 12))

        controls = ttk.Frame(root)
        controls.pack(fill=tk.X)

        ttk.Label(controls, text="Root folder:").grid(row=0, column=0, sticky="w")
        ttk.Entry(controls, textvariable=self.root_folder_var).grid(
            row=1, column=0, sticky="ew", padx=(0, 8)
        )
        ttk.Button(controls, text="Choose…", command=self._choose_root_folder).grid(
            row=1, column=1, sticky="ew", padx=(0, 8)
        )

        ttk.Label(controls, text="Directory name to remove:").grid(
            row=0, column=2, sticky="w"
        )
        ttk.Entry(controls, textvariable=self.folder_name_var).grid(
            row=1, column=2, sticky="ew", padx=(0, 8)
        )

        self.remove_button = ttk.Button(
            controls, text="Apply Deletion", command=self._apply_deletion
        )
        self.remove_button.grid(row=1, column=3, sticky="ew")

        controls.columnconfigure(0, weight=2)
        controls.columnconfigure(1, weight=0)
        controls.columnconfigure(2, weight=1)
        controls.columnconfigure(3, weight=0)

        preview_label = ttk.Label(
            root, text="Preview: directories that will be deleted"
        )
        preview_label.pack(anchor=tk.W, pady=(14, 6))

        preview_frame = ttk.Frame(root)
        preview_frame.pack(fill=tk.BOTH, expand=True)

        self.preview_listbox = tk.Listbox(preview_frame, selectmode=tk.EXTENDED)
        self.preview_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(
            preview_frame, orient=tk.VERTICAL, command=self.preview_listbox.yview
        )
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.preview_listbox.config(yscrollcommand=scrollbar.set)

        status = ttk.Label(root, textvariable=self.status_var)
        status.pack(anchor=tk.W, pady=(10, 0))

    def _bind_events(self):
        self.root_folder_var.trace_add("write", self._on_input_change)
        self.folder_name_var.trace_add("write", self._on_input_change)

    def _on_input_change(self, *_):
        self._update_preview()

    def _choose_root_folder(self):
        chosen = filedialog.askdirectory(title="Choose Root Folder")
        if chosen:
            self.root_folder_var.set(chosen)

    def _update_preview(self):
        root_folder = self.root_folder_var.get().strip()
        folder_name = self.folder_name_var.get().strip()

        self.preview_listbox.delete(0, tk.END)
        self.preview_paths = []

        if not root_folder or not folder_name:
            self.status_var.set("Choose a root folder and enter a folder name.")
            self.remove_button.state(["disabled"])
            return

        if not os.path.isdir(root_folder):
            self.status_var.set("Root folder does not exist.")
            self.remove_button.state(["disabled"])
            return

        self.preview_paths = find_matching_directories(root_folder, folder_name)

        for path in self.preview_paths:
            self.preview_listbox.insert(tk.END, path)

        if self.preview_paths:
            self.status_var.set(
                f"{len(self.preview_paths)} matching directories found."
            )
            self.remove_button.state(["!disabled"])
        else:
            self.status_var.set("No matching directories found.")
            self.remove_button.state(["disabled"])

    def _apply_deletion(self):
        if not self.preview_paths:
            return

        count = len(self.preview_paths)
        answer = messagebox.askyesno(
            title="Confirm Deletion",
            message=(
                f"Delete {count} directories listed in the preview?\n"
                "This action cannot be undone."
            ),
            icon=messagebox.WARNING,
        )
        if not answer:
            return

        deleted_count, failures = delete_matching_directories(self.preview_paths)

        if failures:
            failure_lines = "\n".join(
                f"- {path}: {reason}" for path, reason in failures[:8]
            )
            if len(failures) > 8:
                failure_lines += f"\n... and {len(failures) - 8} more"
            messagebox.showwarning(
                title="Deletion Completed With Errors",
                message=(
                    f"Deleted {deleted_count} of {count} directories.\n\n"
                    f"Failed to delete {len(failures)} directories:\n{failure_lines}"
                ),
            )
        else:
            messagebox.showinfo(
                title="Deletion Complete",
                message=f"Deleted {deleted_count} directories.",
            )

        self._update_preview()


if __name__ == "__main__":
    app = RemoverApp()
    app.mainloop()
