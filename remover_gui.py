import os
import shutil
import tkinter as tk
from collections import defaultdict
from pathlib import Path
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
        self._icon_image = None
        self._choose_icon = None
        self._apply_icon = None

        self._set_window_icon()
        self._build_button_icons()

        self.root_folder_var = tk.StringVar()
        self.folder_name_var = tk.StringVar()
        self.status_var = tk.StringVar(
            value="Choose a root folder and enter a folder name."
        )
        self.preview_paths = []
        self._cached_root_folder = None
        self._directory_index = {}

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
            row=1, column=0, sticky="ew", padx=(0, 8), pady=(0, 10)
        )
        self.choose_button = ttk.Button(
            controls,
            text="Choose…",
            image=self._choose_icon,
            compound=tk.LEFT,
            command=self._choose_root_folder,
        )
        self.choose_button.grid(row=1, column=1, sticky="ew", pady=(0, 10))

        ttk.Label(controls, text="Directory name to remove:").grid(
            row=2, column=0, sticky="w"
        )
        ttk.Entry(controls, textvariable=self.folder_name_var).grid(
            row=3, column=0, sticky="ew", padx=(0, 8)
        )

        controls.columnconfigure(0, weight=1)
        controls.columnconfigure(1, weight=0)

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

        bottom_bar = ttk.Frame(root)
        bottom_bar.pack(fill=tk.X, pady=(10, 0))

        status = ttk.Label(bottom_bar, textvariable=self.status_var)
        status.pack(side=tk.LEFT, anchor=tk.W)

        self.remove_button = ttk.Button(
            bottom_bar,
            text="Apply Deletion",
            image=self._apply_icon,
            compound=tk.LEFT,
            command=self._apply_deletion,
        )
        self.remove_button.pack(side=tk.RIGHT, anchor=tk.E)

    def _set_window_icon(self):
        project_root = Path(__file__).resolve().parent
        icon_candidates = [
            project_root / "assets" / "logo-512.png",
            project_root / "assets" / "logo-1024.png",
        ]

        for icon_path in icon_candidates:
            if icon_path.exists():
                try:
                    self._icon_image = tk.PhotoImage(file=str(icon_path))
                    self.iconphoto(True, self._icon_image)
                    return
                except tk.TclError:
                    continue

    def _build_button_icons(self):
        self._choose_icon = tk.PhotoImage(width=16, height=16)
        self._choose_icon.put("#F6C453", to=(1, 5, 15, 15))
        self._choose_icon.put("#E3B23C", to=(1, 7, 15, 15))
        self._choose_icon.put("#FFE089", to=(3, 3, 9, 6))

        self._apply_icon = tk.PhotoImage(width=16, height=16)
        self._apply_icon.put("#E15B64", to=(4, 2, 12, 4))
        self._apply_icon.put("#D24C55", to=(3, 4, 13, 14))
        self._apply_icon.put("#F5F5F5", to=(6, 6, 10, 12))

    def _bind_events(self):
        self.root_folder_var.trace_add("write", self._on_root_folder_change)
        self.folder_name_var.trace_add("write", self._on_folder_name_change)

    def _on_root_folder_change(self, *_):
        self._cached_root_folder = None
        self._directory_index = {}
        self._update_preview()

    def _on_folder_name_change(self, *_):
        self._update_preview()

    def _choose_root_folder(self):
        chosen = filedialog.askdirectory(title="Choose Root Folder")
        if chosen:
            self.root_folder_var.set(chosen)

    def _build_directory_index(self, root_folder):
        index = defaultdict(list)
        for current_root, dirs, _ in os.walk(root_folder):
            for directory in dirs:
                index[directory].append(os.path.join(current_root, directory))
        return {name: sorted(paths) for name, paths in index.items()}

    def _ensure_directory_index(self, root_folder):
        if self._cached_root_folder == root_folder:
            return True

        self.status_var.set("Indexing directories for selected root folder...")
        self.update_idletasks()

        self._directory_index = self._build_directory_index(root_folder)
        self._cached_root_folder = root_folder
        return True

    def _refresh_directory_index(self):
        root_folder = self.root_folder_var.get().strip()
        self._cached_root_folder = None
        self._directory_index = {}

        if root_folder and os.path.isdir(root_folder):
            self.status_var.set("Refreshing directory index...")
            self.update_idletasks()
            self._directory_index = self._build_directory_index(root_folder)
            self._cached_root_folder = root_folder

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

        self._ensure_directory_index(root_folder)
        self.preview_paths = self._directory_index.get(folder_name, [])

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

        self._refresh_directory_index()
        self._update_preview()


if __name__ == "__main__":
    app = RemoverApp()
    app.mainloop()
