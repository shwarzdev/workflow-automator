import telegram
import config


def format_report(stats):
    lines = []
    lines.append(f"📄 *{stats['filename']}*")
    lines.append(f"Rows: `{stats['rows']}` | Columns: `{stats['columns']}`")
    lines.append(f"Columns: `{', '.join(stats['column_names'])}`")

    if stats["numeric_stats"]:
        lines.append("\n*Numeric summary:*")
        for col, s in stats["numeric_stats"].items():
            null_note = f" _(nulls: {s['nulls']})_" if s["nulls"] > 0 else ""
            lines.append(
                f"• *{col}*{null_note}\n"
                f"  sum `{s['sum']}` | avg `{s['avg']}` | min `{s['min']}` | max `{s['max']}`"
            )
    else:
        lines.append("\n_No numeric columns found._")

    return "\n".join(lines)


def send_report(stats):
    if not config.TELEGRAM_TOKEN or not config.TELEGRAM_CHAT_ID:
        print("[reporter] No Telegram credentials set, skipping send")
        return

    bot = telegram.Bot(token=config.TELEGRAM_TOKEN)
    message = format_report(stats)

    # telegram has a 4096 char limit, just truncate for now
    # TODO: split into multiple messages if needed
    if len(message) > 4000:
        message = message[:4000] + "\n...(truncated)"

    bot.send_message(
        chat_id=config.TELEGRAM_CHAT_ID,
        text=message,
        parse_mode="Markdown",
    )
    print(f"[reporter] Sent report for {stats['filename']}")
