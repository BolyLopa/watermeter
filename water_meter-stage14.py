# === Stage 14: Постраничный вывод ===
# Project: WaterMeter
def paginate(counters, page, page_size):
    start = (page - 1) * page_size
    end = start + page_size
    return counters[start:end]


def validate_page_params(page, page_size):
    if page < 1:
        raise ValueError("Номер страницы должен быть не меньше 1")
    if page_size < 1:
        raise ValueError("Размер страницы должен быть не меньше 1")
    return page, page_size


def build_pagination_meta(counters, page, page_size):
    total_pages = (len(counters) + page_size - 1) // page_size
    return {
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
        "total_items": len(counters),
        "has_prev": page > 1,
        "has_next": page < total_pages,
    }


def render_nav_html(meta, counters, page_size):
    start = (meta["page"] - 1) * page_size
    end = start + page_size
    prev = "prev" if meta["has_prev"] else "disabled"
    next_ = "next" if meta["has_next"] else "disabled"
    items = "".join(
        f'<li class="page-item"><a class="page-link" href="#" data-page="{i + 1}">{i + 1}</a></li>'
        for i in range(start // page_size, end // page_size)
    )
    return (
        '<nav aria-label="Пагинация счётчиков">'
        f'<ul class="pagination">{items}'
        f'<li class="page-item"><a class="page-link" href="#" data-page="{meta["page"] - 1}" '
        f'onclick="if({prev})location.reload()" data-action="{prev}">Предыдущая</a></li>'
        f'<li class="page-item"><a class="page-link" href="#" data-page="{meta["page"] + 1}" '
        f'onclick="if({next_})location.reload()" data-action="{next_}">Следующая</a></li>'
        f"</ul></nav>"
    )
