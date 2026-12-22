import os

def main():
    # Output directory constant
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Text constant
    TEXT = "Your watering habits show neglect except for guests, a bias so blatant that the board has voted to promote the fake plant instead of you."
    
    # Build content
    content = (TEXT).encode().decode() + chr(10)
    
    # Validation
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Validation failed")
    
    # Write to make.fun output dir
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best-effort write to /output/entry.txt if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    # Output info
    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()