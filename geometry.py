
def compute_geometry(
        width,
        height,
        bar_count,
        edge_margin,
        bottom_margin,
        top_margin
):
    if bar_count <= 0:
        return None
    
    pillar_width = int((width - 2*edge_margin) / bar_count)

    used_width = pillar_width * bar_count
    leftover = (width - 2*edge_margin) - used_width
    left_offset = edge_margin + leftover // 2

    length_multiplier = (height - (bottom_margin + top_margin)) / bar_count

    return{
        "pillar_width": pillar_width,
        "left_offset": left_offset,
        "length_multiplier": length_multiplier
    }