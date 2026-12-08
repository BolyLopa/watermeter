# === Stage 17: Статусы записей ===
# Project: WaterMeter
LIFE_CYCLE_STATUS = ("новый", "в эксплуатации", "на поверке", "выключен", "утилизирован")

TRANSITIONS = {
    "новый": ("в эксплуатации", "на поверке"),
    "в эксплуатации": ("на поверке", "выключен"),
    "на поверке": ("в эксплуатации"),
    "выключен": ("утилизирован"),
    "утилизирован": (),
}


def is_valid_transition(current, target):
    if current not in LIFE_CYCLE_STATUS:
        return False
    if target not in LIFE_CYCLE_STATUS:
        return False
    return target in TRANSITIONS[current]


def apply_transition(counter, target):
    if is_valid_transition(counter.status, target):
        counter.status = target
        return True
    return False
