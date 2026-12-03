import seaborn as sns


####################################
#
# Color Definitions
#
####################################
MUTED_COLORS = sns.color_palette("muted")
PALETTE = {
    "guardian": MUTED_COLORS[0],
    "Guardian": MUTED_COLORS[0],

    "cynic": MUTED_COLORS[7],
    "Cynic": MUTED_COLORS[7],

    "pragmatist": MUTED_COLORS[1],
    "Pragmatist": MUTED_COLORS[1],

    "general": MUTED_COLORS[9],
    "General": MUTED_COLORS[9],
}







####################################
#
# Column Definitions
#
####################################

PPB_COLUMNS = ['PP17_01', 'PP17_02', 'PP17_03', 'PP17_04']             # Privacy Protection Behavior
PC_COLUMNS = ['PP16_01', 'PP16_02', 'PP16_03']                         # Privacy Concern
A_COLUMNS = ['PP15_04', 'PP15_05', 'PP15_06']                          # Awareness
E_COLUMNS = ['PP15_01', 'PP15_02', 'PP15_03']                          # Experience
NP_COLUMNS = ['PP16_07', 'PP16_08', 'PP16_09']                         # Need for Privacy
TOC_COLUMNS = ['PP16_04', 'PP16_05', 'PP16_06']                        # Trust in Online Companies
PE_COLUMNS = ['PP15_07', 'PP15_08', 'PP15_09', 'PP15_10']              # Privacy Efficacy
R_COLUMNS = ['PP17_05', 'PP17_06', 'PP17_07', 'PP17_08', 'PP17_09']    # Reasoning


# Mapping column names to the privacy persona questionnaire by Schomakers et al.
SCHOMAKERS2ITEM = {
    # Protection Behavior
    'Behavior_1': 'PP17_01',
    'Behavior_2': 'PP17_02',
    'Behavior_3': 'PP17_03',
    'Behavior_4': 'PP17_04',

    # Privacy Concern
    'Concern_1': 'PP16_01',
    'Concern_2': 'PP16_02',
    'Concern_3': 'PP16_03',

    # Awareness
    'Awareness_1': 'PP15_04',
    'Awareness_2': 'PP15_05',
    'Awareness_3': 'PP15_06',

    # Experience
    'Experience_1': 'PP15_01',
    'Experience_2': 'PP15_02',
    'Experience_3': 'PP15_03',

    # Need for Privacy
    'Need_1': 'PP16_07',
    'Need_2': 'PP16_08',
    'Need_3': 'PP16_09',

    # Trust in Online Companies
    'Trust_1': 'PP16_04',
    'Trust_2': 'PP16_05',
    'Trust_3': 'PP16_06',

    # Privacy Efficacy
    'Efficacy_1': 'PP15_07',
    'Efficacy_2': 'PP15_08',
    'Efficacy_3': 'PP15_09',
    'Efficacy_4': 'PP15_10',

    # Reasoning
    'Reasoning_1': 'PP17_05',
    'Reasoning_2': 'PP17_06',
    'Reasoning_3': 'PP17_07',
    'Reasoning_4': 'PP17_08',
    'Reasoning_5': 'PP17_09'
}

INVERSE_ITEMS = ["PP15_06", "PP15_09", "PP15_10", "PP16_03", "PP16_09", "PP17_03", "PP17_04"]


# Mapping column names to metadata names for ranking task
METADATA_MAPPING = {
    'ME01_01': "Name",
    'ME01_02': "Developer",
    'ME01_03': "Version",
    'ME01_04': "Release Date",
    'ME01_05': "Date of Last Update",
    'ME01_07': "Contact Details",
    'ME01_08': "Website Link",
    'ME01_09': "Browser Link",
    'ME01_10': "Genre",
    'ME01_11': "Subcategories",
    'ME01_12': "IAB Categories",
    'ME01_13': "USK Rating",
    'ME01_14': "Description",
    'ME01_16': "Content Information",
    'ME01_17': "Change Log",
    'ME01_18': "Icon",
    'ME01_19': "Images",
    'ME01_20': "Video Preview",
    'ME01_21': "Video Image",
    'ME01_22': "Ratings",
    'ME01_25': "Details on Ratings",
    'ME01_26': "Comments",
    'ME01_28': "Sentiment of Comments",
    'ME01_29': "Details on Comments",
    'ME01_30': "Number of Downloads",
    'ME01_33': "Details on Downloads",
    'ME01_34': "Usage Frequency",
    'ME01_36': "Active Users",
    'ME01_37': "Details on Active Users",
    'ME01_38': "Age Distribution",
    'ME01_39': "Gender Distribution",
    'ME01_40': "Features & Services",
    'ME01_42': "SD Card",
    'ME01_45': "Language Availability",
    'ME01_46': "Android Version",
    'ME01_49': "Memory Requirements",
    'ME01_50': "Test or Beta Version",
    'ME01_51': "TV & Smartwatch",
    'ME01_52': "Pre-Registration",
    'ME01_53': "Early Access",
    'ME01_54': "Play Pass",
    'ME01_55': "Editors' Choice",
    'ME01_56': "Top Developer",
    'ME01_57': "Similar Apps",
    'ME01_61': "Rank",
    'ME01_62': "Rank Regarding Usage",
    'ME01_63': "Rank History",
    'ME01_66': "Price",
    'ME01_68': "In-App-Purchases",
    'ME01_70': "Advertising",
    'ME01_71': "Data Safety Information",
    'ME01_73': "Tracker",
    'ME01_75': "Permissions",
    'ME01_76': "Dangerous Permissions",
    'ME01_77': "Malware",
    'ME01_78': "Security Score",
    'ME01_79': "Country Availability",
}

# Mapping column names to metadata names for rating task
TOP_METADATA_MAPPING = {
    'ME11_01': "Name",
    'ME11_02': "Developer",
    'ME11_03': "Version",
    'ME11_04': "Release Date",
    'ME11_05': "Date of Last Update",
    'ME11_07': "Contact Details",
    'ME11_08': "Website Link",
    'ME11_09': "Browser Link",
    'ME11_10': "Genre",
    'ME11_11': "Subcategories",
    'ME11_12': "IAB Categories",
    'ME11_13': "USK Rating",
    'ME11_14': "Description",
    'ME11_16': "Content Information",
    'ME11_17': "Change Log",
    'ME11_18': "Icon",
    'ME11_19': "Images",
    'ME11_20': "Video Preview",
    'ME11_21': "Video Image",
    'ME11_22': "Ratings",
    'ME11_25': "Details on Ratings",
    'ME11_26': "Comments",
    'ME11_28': "Sentiment of Comments",
    'ME11_29': "Details on Comments",
    'ME11_30': "Number of Downloads",
    'ME11_33': "Details on Downloads",
    'ME11_34': "Usage Frequency",
    'ME11_36': "Active Users",
    'ME11_37': "Details on Active Users",
    'ME11_38': "Age Distribution",
    'ME11_39': "Gender Distribution",
    'ME11_40': "Features & Services",
    'ME11_42': "SD Card",
    'ME11_45': "Language Availability",
    'ME11_46': "Android Version",
    'ME11_49': "Memory Requirements",
    'ME11_50': "Test or Beta Version",
    'ME11_51': "TV & Smartwatch",
    'ME11_52': "Pre-Registration",
    'ME11_53': "Early Access",
    'ME11_54': "Play Pass",
    'ME11_55': "Editors' Choice",
    'ME11_56': "Top Developer",
    'ME11_57': "Similar Apps",
    'ME11_61': "Rank",
    'ME11_62': "Rank Regarding Usage",
    'ME11_63': "Rank History",
    'ME11_66': "Price",
    'ME11_68': "In-App-Purchases",
    'ME11_70': "Advertising",
    'ME11_71': "Data Safety Information",
    'ME11_73': "Tracker",
    'ME11_75': "Permissions",
    'ME11_76': "Dangerous Permissions",
    'ME11_77': "Malware",
    'ME11_78': "Security Score",
    'ME11_79': "Country Availability",
}
