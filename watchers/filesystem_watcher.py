"""
File System Watcher

Monitors a drop folder for new files and creates action files for Claude to process.
This is the Bronze Tier watcher - simple, reliable, and doesn't require API credentials.

Usage:
    python filesystem_watcher.py /path/to/vault /path/to/drop_folder
"""

import sys
import hashlib
import time
from pathlib import Path
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))
from base_watcher import BaseWatcher


class DropFolderHandler(FileSystemEventHandler):
    """Handler for file system events in the drop folder."""
    
    def __init__(self, watcher: 'FileSystemWatcher'):
        self.watcher = watcher
    
    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return
        
        source_path = Path(event.src_path)
        
        # Skip hidden files and temporary files
        if source_path.name.startswith('.') or source_path.suffix == '.tmp':
            return
        
        self.watcher.process_file(source_path)


class FileSystemWatcher(BaseWatcher):
    """
    Watches a drop folder for new files and creates action files.
    
    When a file is dropped into the monitored folder, this watcher:
    1. Detects the new file
    2. Creates a markdown action file with metadata
    3. Tracks the file to avoid reprocessing
    """
    
    def __init__(self, vault_path: str, drop_folder: str = None, check_interval: int = 5):
        """
        Initialize the file system watcher.
        
        Args:
            vault_path: Path to the Obsidian vault root
            drop_folder: Path to the drop folder (defaults to vault/Inbox)
            check_interval: Seconds between checks (default: 5 for responsive file drops)
        """
        super().__init__(vault_path, check_interval)
        
        self.drop_folder = Path(drop_folder) if drop_folder else self.inbox
        self.file_hashes: set = set()
        
        # Ensure drop folder exists
        self.drop_folder.mkdir(parents=True, exist_ok=True)
        
        self.logger.info(f'Drop folder: {self.drop_folder}')
    
    def _calculate_hash(self, filepath: Path) -> str:
        """Calculate MD5 hash of a file for duplicate detection."""
        hash_md5 = hashlib.md5()
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    
    def check_for_updates(self) -> list:
        """
        Check for new files in the drop folder.
        
        Note: This method is called by the base class but the actual
        file detection is handled by the watchdog event handler.
        This method returns an empty list as a fallback.
        """
        return []
    
    def process_file(self, filepath: Path):
        """
        Process a newly dropped file.
        
        Args:
            filepath: Path to the new file
        """
        try:
            # Calculate hash for duplicate detection
            file_hash = self._calculate_hash(filepath)
            
            if file_hash in self.file_hashes:
                self.logger.debug(f'File already processed: {filepath}')
                return
            
            # Create action file
            action_file = self.create_action_file(filepath)
            
            if action_file:
                self.file_hashes.add(file_hash)
                self.logger.info(f'Processed file: {filepath} -> {action_file}')
        
        except Exception as e:
            self.logger.error(f'Error processing file {filepath}: {e}', exc_info=True)
    
    def create_action_file(self, filepath: Path) -> Path:
        """
        Create a markdown action file for the dropped file.
        
        Args:
            filepath: Path to the dropped file
            
        Returns:
            Path to the created action file
        """
        try:
            # Get file metadata
            stat = filepath.stat()
            file_size = stat.st_size
            created_time = datetime.fromtimestamp(stat.st_ctime).isoformat()
            modified_time = datetime.fromtimestamp(stat.st_mtime).isoformat()
            
            # Generate unique ID from filename and timestamp
            unique_id = hashlib.md5(f"{filepath.name}{created_time}".encode()).hexdigest()[:8]
            
            # Determine file type category
            extension = filepath.suffix.lower()
            file_type = {
                '.pdf': 'document',
                '.doc': 'document',
                '.docx': 'document',
                '.txt': 'text',
                '.md': 'markdown',
                '.xls': 'spreadsheet',
                '.xlsx': 'spreadsheet',
                '.csv': 'spreadsheet',
                '.jpg': 'image',
                '.jpeg': 'image',
                '.png': 'image',
                '.gif': 'image',
                '.mp3': 'audio',
                '.wav': 'audio',
                '.mp4': 'video',
                '.avi': 'video',
            }.get(extension, 'other')
            
            # Create markdown content
            content = f'''---
type: file_drop
original_name: {filepath.name}
file_type: {file_type}
size: {file_size}
size_human: {self._format_size(file_size)}
created: {created_time}
modified: {modified_time}
status: pending
priority: normal
---

# File Drop for Processing

## File Information

| Property | Value |
|----------|-------|
| **Original Name** | `{filepath.name}` |
| **File Type** | {file_type} |
| **Size** | {self._format_size(file_size)} |
| **Created** | {created_time} |
| **Modified** | {modified_time} |

## Content Preview

'''
            
            # Add content preview for text files
            if extension in ['.txt', '.md', '.csv', '.json', '.xml', '.html']:
                try:
                    preview = filepath.read_text(encoding='utf-8')[:500]
                    content += f"```\n{preview}\n"
                    if len(preview) >= 500:
                        content += "... (truncated)\n"
                    content += "```\n"
                except Exception as e:
                    content += f"*Could not preview content: {e}*\n"
            else:
                content += f"*{extension.upper()} file - requires appropriate application to view*\n"
            
            content += '''
## Suggested Actions

- [ ] Review file content
- [ ] Categorize and file appropriately
- [ ] Extract any actionable items
- [ ] Move original file to archive or delete

## Notes

*Add any notes or context about this file here*

---
*Created by FileSystem Watcher*
'''
            
            # Generate filename
            filename = self._generate_filename('FILE', unique_id)
            
            # Write action file
            action_file = self._create_markdown_file(filename, content)
            
            return action_file
        
        except Exception as e:
            self.logger.error(f'Error creating action file for {filepath}: {e}', exc_info=True)
            return None
    
    def _format_size(self, size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"
    
    def run(self):
        """
        Main run loop using watchdog observer.
        """
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Vault path: {self.vault_path}')
        self.logger.info(f'Drop folder: {self.drop_folder}')
        
        # Setup watchdog observer
        event_handler = DropFolderHandler(self)
        observer = Observer()
        observer.schedule(event_handler, str(self.drop_folder), recursive=False)
        observer.start()
        
        self.logger.info(f'Watching for new files in: {self.drop_folder}')
        print(f"\n✅ FileSystem Watcher is running...")
        print(f"📁 Drop files into: {self.drop_folder}")
        print(f"📝 Action files will be created in: {self.needs_action}")
        print("\nPress Ctrl+C to stop\n")
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.logger.info(f'{self.__class__.__name__} stopped by user')
            observer.stop()
        except Exception as e:
            self.logger.error(f'Fatal error: {e}', exc_info=True)
            observer.stop()
            raise
        
        observer.join()


def main():
    """Main entry point for the filesystem watcher."""
    if len(sys.argv) < 2:
        print("Usage: python filesystem_watcher.py <vault_path> [drop_folder]")
        print("\nArguments:")
        print("  vault_path   - Path to your Obsidian vault root")
        print("  drop_folder  - Path to drop folder (optional, defaults to vault/Inbox)")
        sys.exit(1)
    
    vault_path = sys.argv[1]
    drop_folder = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Validate vault path
    if not Path(vault_path).exists():
        print(f"Error: Vault path does not exist: {vault_path}")
        sys.exit(1)
    
    watcher = FileSystemWatcher(vault_path, drop_folder)
    watcher.run()


if __name__ == '__main__':
    main()
