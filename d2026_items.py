from header_items import itp_civilian, itp_merchandise
from module_items_calradia_medieval import calradia_medieval_gear_ids

civilian_item_ids = set(['black_greaves', 'courtly_outfit', 'nobleman_outfit', 'mail_with_tunic_red', 'mail_with_tunic_green', 'black_armor', 'court_hat', 'black_helmet', 'court_dress', 'rich_outfit', 'khergit_guard_armor', 'khergit_war_helmet', 'khergit_helmet', 'khergit_guard_boots', 'khergit_guard_helmet', 'khergit_cavalry_helmet', 'mail_and_plate', 'light_mail_and_plate', 'byzantion_helmet_a', 'magyar_helmet_a', 'rus_helmet_a', 'sipahi_helmet_a', 'shahi', 'rabati'])

def modmerge(var_set):
    items = var_set["items"]
    for idx, item in enumerate(items):
        item_list = list(item)
        if item[0] in civilian_item_ids:
            item_list[3] |= itp_civilian
        if item[0] in calradia_medieval_gear_ids:
            item_list[3] &= ~itp_merchandise
        items[idx] = tuple(item_list) if isinstance(item, tuple) else item_list

