import services
import sims4.commands
from sims4.resources import Types, get_resource_key
import sims4.core_services
from sims4.tuning.instance_manager import InstanceManager
from traceback import format_exc

def GetMotive(sim_info, instance_id):
  instance_manager = services.get_instance_manager(Types(865846717))
  resource_key = get_resource_key(int(instance_id), Types(865846717))
  return instance_manager.get(resource_key)

def MaxMotive(sim_info, instance_id):
  Motive = GetMotive(sim_info, instance_id)
  sim_info.commodity_tracker.set_value(Motive, Motive.max_value)

def get_sim_info(sim_id=None):
  target_sim = None
  if sim_id:
    target_sim = services.sim_info_manager().get(int(sim_id))
  if not target_sim:
    client = services.client_manager().get_first_client()
    target_sim = client.active_sim.sim_info
  return target_sim

@sims4.commands.Command('dr.refill_hunger', command_type=sims4.commands.CommandType.Live)
def refill_hunger(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling hunger....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 151035) #Cat
    else:
      MaxMotive(sim_info, 151031) #Dog

@sims4.commands.Command('dr.refill_hygiene', command_type=sims4.commands.CommandType.Live)
def refill_hygiene(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling hygiene....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 157055) #Cat
    else:
      MaxMotive(sim_info, 157056) #Dog

@sims4.commands.Command('dr.refill_energy', command_type=sims4.commands.CommandType.Live)
def refill_energy(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling energy....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 151037) #Cat
    else:
      MaxMotive(sim_info, 151033) #Dog

@sims4.commands.Command('dr.refill_bladder', command_type=sims4.commands.CommandType.Live)
def refill_bladder(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling bladder....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 151036) #Cat
    else:
      MaxMotive(sim_info, 151032) #Dog

@sims4.commands.Command('dr.refill_affection', command_type=sims4.commands.CommandType.Live)
def refill_affection(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling affection....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 151038) #Cat
    else:
      MaxMotive(sim_info, 151034) #Dog

@sims4.commands.Command('dr.refill_play', command_type=sims4.commands.CommandType.Live)
def refill_play(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling play....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 157718) #Cat
    else:
      MaxMotive(sim_info, 158699) #Dog

@sims4.commands.Command('dr.refill_bowel', command_type=sims4.commands.CommandType.Live)
def refill_fun(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling bowel....')
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 3:
      MaxMotive(sim_info, 157949) #Cat
    else:
      MaxMotive(sim_info, 158698) #Dog

@sims4.commands.Command('dr.refill_all', command_type=sims4.commands.CommandType.Live)
def refill_all(sim_id=None, _connection=None):
  output = sims4.commands.CheatOutput(_connection)
  output('Refilling all....')
  refill_fun(sim_id, _connection)
  refill_play(sim_id, _connection)
  refill_affection(sim_id, _connection)
  refill_bladder(sim_id, _connection)
  refill_energy(sim_id, _connection)
  refill_hygiene(sim_id, _connection)
  refill_hunger(sim_id, _connection)
  sim_info = get_sim_info(sim_id)
  if sim_info.commodity_tracker is not None:
    if sim_info.species == 2:
      sim_info.commodity_tracker.set_value(GetMotive(sim_id, 166678), 2880.0) #Dog

  # sim_info = get_sim_info(sim_id)
  # if sim_info.commodity_tracker is not None:
    # sim_info.commodity_tracker.set_all_commodities_to_max(visible_only=True)

@sims4.commands.Command('dr.display_stats', command_type=sims4.commands.CommandType.Live)
def display_stats(sim_id=None, _connection=None):
  from sims.sim_dialogs import SimPersonalityAssignmentDialog, PersonalityAssignmentDialogStyle
  from ui.ui_dialog import UiDialog, ButtonType, UiDialogResponse
  from sims4.localization import LocalizationHelperTuning

  output = sims4.commands.CheatOutput(_connection)
  sim_info = get_sim_info(sim_id)
  output('Species: {}'.format(sim_info.species))
  if sim_info.commodity_tracker is not None:
    for stat_type in list(sim_info.commodity_tracker._statistics):
      stat = sim_info.commodity_tracker.get_statistic(stat_type)
      output('Stat: {}'.format(stat))
  try:
    from sims4.localization import LocalizationHelperTuning, _create_localized_string, TunableLocalizedStringFactory
    from ui.ui_dialog_notification import UiDialogNotification
    from distributor.shared_messages import IconInfoData

    Stats = '\n\n\n'
    Tracker = sim_info.commodity_tracker
    isCat = sim_info.species == 3

    BowelStat = Tracker.get_statistic(GetMotive(sim_info, (157949 if isCat else 158698)))
    Stats += 'Bowel: {} / {}\n'.format(round(BowelStat.get_value()), round(BowelStat.max_value))
    PlayStat = Tracker.get_statistic(GetMotive(sim_info, (157718 if isCat else 158699)))
    Stats += 'Play: {} / {}\n'.format(round(PlayStat.get_value()), round(PlayStat.max_value))
    AffectionStat = Tracker.get_statistic(GetMotive(sim_info, (151038 if isCat else 151034)))
    Stats += 'Affection: {} / {}\n'.format(round(AffectionStat.get_value()), round(AffectionStat.max_value))
    BladderStat = Tracker.get_statistic(GetMotive(sim_info, (151036 if isCat else 151032)))
    Stats += 'Bladder: {} / {}\n'.format(round(BladderStat.get_value()), round(BladderStat.max_value))
    EnergyStat = Tracker.get_statistic(GetMotive(sim_info, (151037 if isCat else 151033)))
    Stats += 'Energy: {} / {}\n'.format(round(EnergyStat.get_value()), round(EnergyStat.max_value))
    HygieneStat = Tracker.get_statistic(GetMotive(sim_info, (157055 if isCat else 157056)))
    Stats += 'Hygiene: {} / {}\n'.format(round(HygieneStat.get_value()), round(HygieneStat.max_value))
    HungerStat = Tracker.get_statistic(GetMotive(sim_info, (151035 if isCat else 151031)))
    Stats += 'Hunger: {} / {}\n'.format(round(HungerStat.get_value()), round(HungerStat.max_value))

    notification = UiDialogNotification.TunableFactory().default((sim_info), text=(lambda **_: LocalizationHelperTuning.get_raw_text(Stats)))
    notification.show_dialog(icon_override=IconInfoData(obj_instance=(sim_info)))
  except:
    output('{}'.format(format_exc()))

# Pet object tunings that should show the "Fufill Needs" menu.
PET_TUNING_IDS = (174619, 120620, 120621)

# Instance IDs of the interactions in dr_pet_needs.package.
PET_INTERACTION_IDS = (
  14479249165214197060, # hunger
  13376000821975262390, # hygiene
  15271725439785562089, # energy
  12137778756978382021, # bladder
  14710591359784106784, # affection
  16601517498911425599, # play
  16375935259009340484, # bowel
  13833446338583472302, # all
  18304466400966425120, # display stats
)

def offer_pet_interactions(object_tunings):
  found = [services.affordance_manager().get(i) for i in PET_INTERACTION_IDS]
  interactions = tuple(i for i in found if i is not None)
  for tuning_id in PET_TUNING_IDS:
    # The OBJECT manager is a DefinitionManager: its own get() looks up definitions, not tunings.
    pet = InstanceManager.get(object_tunings, tuning_id)
    if pet is not None:
      pet._super_affordances += interactions

# The game calls this back once object tuning has loaded.
services.get_instance_manager(Types.OBJECT).add_on_load_complete(offer_pet_interactions)
