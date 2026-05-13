import seedir
import pathlib
import sys
import pyperclip 

def main():
    target_path = pathlib.Path.cwd()
    
    if len(sys.argv) > 1:
        target_path = pathlib.Path(sys.argv[1]).resolve()

    print(f'Displaying the tree for: {target_path}\n')

    tree_output = seedir.seedir(
        path=str(target_path),
        exclude_folders=['.vscode', '.venv', '__pycache__', '.git', '.idea', 'build', '*.egg-info'],
        style='lines',
        depthlimit=5,
        printout=False  
    )
    
    print(tree_output)

    try:
        pyperclip.copy(tree_output)
        print("\n✅ Tree copied to clipboard!")
    except Exception as e:
        print(f"\n❌ Failed to copy to clipboard: {e}")

if __name__ == '__main__':
    main()