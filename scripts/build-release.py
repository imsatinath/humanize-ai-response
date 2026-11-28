"""Build the skill ZIP and standalone prompt from the same source files."""

import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "humanize-ai-response"
REFERENCE_LINK = re.compile(r"(?:local )?\[([^\]]+)\]\((references/[^)]+\.md)\)")


def build_prompt(skill_text, references):
    _, frontmatter, body = skill_text.split("---\n", 2)
    if not re.search(rf"^name: {SKILL_NAME}$", frontmatter, re.MULTILINE):
        raise ValueError("SKILL.md frontmatter must name the release skill")

    titles = {
        path: text.splitlines()[0].removeprefix("# ")
        for path, text in references.items()
    }

    def inline_link(match):
        label, path = match.groups()
        return f'{label} (see “{titles[path]}” below)'

    body = REFERENCE_LINK.sub(inline_link, body.strip())
    intro = (
        "Use the following instructions when I ask you to draft, revise, or audit "
        "writing, or to describe my voice. The supporting guidance is included "
        "below. If you cannot access a named file, ask me for the relevant text. "
        "Return the revision in chat if you cannot edit the file."
    )
    sections = [intro, body, *(text.strip() for text in references.values())]
    return "\n\n---\n\n".join(sections) + "\n"


def main():
    skill = ROOT / "SKILL.md"
    reference_files = sorted((ROOT / "references").rglob("*.md"))
    references = {
        path.relative_to(ROOT).as_posix(): path.read_text(encoding="utf-8")
        for path in reference_files
    }
    prompt = build_prompt(skill.read_text(encoding="utf-8"), references)
    files = [skill, *reference_files, ROOT / "agents" / "openai.yaml"]
    contents = [(file.relative_to(ROOT).as_posix(), file.read_bytes()) for file in files]

    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    archive_path = output / f"{SKILL_NAME}.zip"
    with ZipFile(archive_path, "w") as archive:
        for path, data in contents:
            entry = ZipInfo(f"{SKILL_NAME}/{path}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)

    prompt_path = output / "PROMPT.md"
    prompt_path.write_bytes(prompt.encode("utf-8"))
    print(f"Built {archive_path.relative_to(ROOT)} and {prompt_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
