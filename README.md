
# Smart File Organizer 🗂️

A simple Python automation tool that organizes files
into folders based on their extensions.

## Description

Smart File Organizer helps users manage messy directories
by automatically sorting files into categories such as
Images, Documents, Videos, and Audio.

## Features

- Automatically detects file extensions.
- Creates folders if they don't exist.
- Moves files into appropriate folders.
- Supports multiple file types.
- Simple and beginner-friendly Python code.

## Technologies Used

- Python 3
- os module
- shutil module

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/smart-file-organizer.git
```

Navigate to the project:

```bash
cd smart-file-organizer
```

## Usage

Run the Python script:

```bash
python file_organizer.py
```

Enter the directory path when prompted.

## Example

Before:

```text
Downloads/
├── photo.jpg
├── report.pdf
├── movie.mp4
└── song.mp3
```

After:

```text
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Videos/
│   └── movie.mp4
└── Audio/
    └── song.mp3
```

## License

This project is licensed under the MIT License.
