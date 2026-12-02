import html

from user_info.domain.model.user_info import UserInfo


def format_user_info(name: str, info: UserInfo) -> str:
    lines = [f"🐛 <b>Debugueando a {name}</b>", ""]
    for section in info.sections:
        lines.append(f"<b>{html.escape(section.title)}</b>")
        lines.extend(html.escape(line) for line in section.lines)
        lines.append("")
    return "\n".join(lines).rstrip()
