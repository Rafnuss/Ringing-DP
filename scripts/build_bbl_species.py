"""Write translations/bbl/species.csv: BBL species numbers and alpha codes to Avibase concepts.

The Bird Banding Laboratory (BBL) has no list of species that a program can read. The codes come from:

- the species list of the North American Breeding Bird Survey, also of the USGS, which uses the same
  numbers (AOU) and gives most 4-letter codes;
- the BBL Memos to All Banders 105 and 109 and the North American Banders' Manual for Waterfowl, for
  the BBL's own numbers and codes (BBL below, reviewed by hand).

The Avibase concepts come from the integrated eBird/Clements checklist and, for species before a split,
from Avibase itself. A number and its alpha code are two rows with the same concept.

- same English name: `exact`;
- another name, a group or a species split since: chosen by hand, in BBL and ALPHA below.

`note` starts with the name in the source; a comment follows after a semicolon.

    python scripts/build_bbl_species.py --bbs species_list.csv \
        --checklist ebird_clements_2026_integrated_checklist.csv
"""
import argparse
import csv
import re
from pathlib import Path

TARGET = Path(__file__).resolve().parent.parent / "translations" / "bbl" / "species.csv"

SURVEY = "code not confirmed by the BBL"
BEFORE = "the species before it was split"

# number: (alpha code or "", name, scientific name in the checklist or "avibase-…", match[, comment]).
# These come before the Breeding Bird Survey list.
BBL = {
    # Waterfowl
    "1326": ("MBDH", "Mallard x American Black Duck hybrid", "Anas platyrhynchos x rubripes", "exact"),
    "1331": ("", "Mexican Duck", "Anas diazi", "exact"),
    "1390": ("AGWT", "American Green-winged Teal", "Anas crecca carolinensis", "exact"),
    "1401": ("UNTE", "Unidentified Teal", "Anatidae sp. (teal sp.)", "exact"),
    "1489": ("", "Greater/Lesser Scaup", "Aythya marila/affinis", "exact"),
    "1512": ("", "Common/Barrow's Goldeneye", "Bucephala clangula/islandica", "exact"),
    "1690": ("LSGO", "Lesser Snow Goose", "Anser caerulescens caerulescens", "exact"),
    "1691": ("BLGO", "Blue Goose", "Anser caerulescens caerulescens", "broad", "the blue form"),
    "1703": ("SRGH", "Snow x Ross's Goose hybrid", "Anser caerulescens x rossii", "exact"),
    "1720": ("CAGO", "Canada Goose", "Branta canadensis", "exact"),
    "1721": ("ACGO", "Aleutian Cackling Goose", "Branta hutchinsii leucopareia", "exact"),
    "1722": ("MCGO", "Minima Cackling Goose", "Branta hutchinsii minima", "exact"),
    "1723": ("LCGO", "Large Canada Goose", "Branta canadensis moffitti/maxima", "close"),
    "1724": ("TCGO", "Taverner's Cackling Goose", "Branta hutchinsii taverneri", "exact"),
    "1725": ("RCGO", "Richardson's Cackling Goose", "Branta hutchinsii hutchinsii", "exact"),
    "1726": ("DCGO", "Dusky Canada Goose", "Branta canadensis occidentalis", "exact"),
    "1729": ("SCGO", "Small Canada/Cackling Goose", "Branta hutchinsii/canadensis", "broad"),
    "1740": ("", "Black Brant", "Branta bernicla nigricans", "exact"),
    "1782": ("MUSW", "Mute Swan", "Cygnus olor", "exact"),
    # Seabirds, gulls and waterbirds
    "0130": ("ATPU", "Atlantic Puffin", "Fratercula arctica", "exact"),
    "0315": ("", "Common/Thick-billed Murre", "Uria lomvia/aalge", "exact"),
    "0391": ("DOGU", "Dolphin Gull", "Leucophaeus scoresbii", "exact"),
    "0495": ("", "Western x Glaucous-winged Gull hybrid", "Larus occidentalis x glaucescens", "exact"),
    "0510": ("HERG", "Herring Gull", "Larus smithsonianus/argentatus", "close", BEFORE),
    "0534": ("", "Unidentified gull", "Larinae sp.", "exact"),
    "0542": ("BEGU", "Belcher's Gull", "Larus belcheri", "exact"),
    "0550": ("UMGU", "Unidentified Mew Gull", "Larus canus/brachyrhynchus", "exact"),
    "0634": ("", "Unidentified tern", "Sterninae sp.", "exact"),
    "0652": ("GCTE", "Great Crested Tern", "Thalasseus bergii", "exact"),
    "0821": ("LAAL", "Laysan Albatross", "Phoebastria immutabilis", "exact"),
    "0823": ("WCAL", "White-capped Albatross", "Thalassarche cauta", "close"),
    "0880": ("UCSH", "Unidentified Cory's Shearwater (Scopoli's/Cory's)", "Calonectris borealis/diomedea", "exact"),
    "0882": ("COSH", "Cory's Shearwater", "Calonectris borealis", "exact"),
    "0883": ("SCSH", "Scopoli's Shearwater", "Calonectris diomedea", "exact"),
    "0920": ("SASH", "Sargasso Shearwater", "Puffinus lherminieri", "exact"),
    "1150": ("UBBO", "Unidentified Brown Booby (Cocos/Brown)", "Sula leucogaster/brewsteri", "exact"),
    "1151": ("BRBO", "Brown Booby", "Sula leucogaster", "exact"),
    "1152": ("COBO", "Cocos Booby", "Sula brewsteri", "exact"),
    "1205": ("", "Neotropic/Double-crested Cormorant", "Nannopterum auritum/brasilianum", "exact"),
    "1206": ("", "Double-crested/Great Cormorant", "Phalacrocorax carbo/Nannopterum auritum", "exact"),
    "1207": ("", "Unidentified west coast cormorant", "Phalacrocoracidae sp.", "broad"),
    "1861": ("", "Glossy/White-faced Ibis", "Plegadis falcinellus/chihi", "exact"),
    "1871": ("HYIB", "Hybrid Ibis", "Plegadis falcinellus x chihi", "close", "the parents are not given"),
    "1872": ("UNIB", "Unidentified Ibis", "Threskiornithidae sp. (ibis sp.)", "exact"),
    "1920": ("", "Great White Heron", "Ardea herodias occidentalis", "exact"),
    "1945": ("", "Unidentified heron or egret", "Ardeidae sp.", "exact"),
    "2001": ("WECE", "Western Cattle-Egret", "Ardea ibis", "exact"),
    "2035": ("", "Black-crowned/Yellow-crowned Night Heron", "Nyctanassa violacea/Nycticorax nycticorax", "exact"),
    "0012": ("", "Western/Clark's Grebe", "Aechmophorus occidentalis/clarkii", "exact"),
    # Rails and shorebirds
    "2580": ("WILL", "Willet", "Tringa semipalmata/inornata", "exact", BEFORE),
    "2650": ("WHIM", "Whimbrel", "Numenius hudsonicus/phaeopus", "close", BEFORE),
    "2090": ("", "Clapper/King Rail", "Rallus elegans/crepitans", "exact"),
    "2111": ("", "California Ridgway's Rail", "Rallus obsoletus obsoletus", "exact"),
    "2327": ("", "Short-billed/Long-billed Dowitcher", "Limnodromus griseus/scolopaceus", "exact"),
    "2429": ("", "Unidentified small sandpiper (peep)", "Calidris sp. (peep sp.)", "exact"),
    "2555": ("", "Greater/Lesser Yellowlegs", "Tringa flavipes/melanoleuca", "exact"),
    "2781": ("", "Western Snowy Plover", "Anarhynchus nivosus nivosus", "close"),
    "2790": ("SISP", "Siberian Sand-Plover", "Anarhynchus mongolus", "exact"),
    # Grouse, doves, cuckoos, nightjars and hummingbirds
    "2973": ("", "Dusky/Sooty Grouse", "Dendragapus obscurus/fuliginosus", "exact"),
    "3875": ("", "Yellow-billed/Black-billed Cuckoo", "Coccyzus americanus/erythropthalmus", "exact"),
    "4205": ("", "Lesser/Common Nighthawk", "Chordeiles sp.", "broad"),
    "4206": ("", "Common/Antillean Nighthawk", "Chordeiles minor/gundlachii", "exact"),
    "4271": ("GVIO", "Mexican Violetear", "Colibri thalassinus", "exact"),
    "4295": ("", "Ruby-throated/Black-chinned Hummingbird", "Archilochus colubris/alexandri", "exact"),
    "4335": ("", "Rufous/Allen's Hummingbird", "Selasphorus rufus/sasin", "exact"),
    "4402": ("", "Unidentified hummingbird", "Trochilidae sp.", "exact"),
    # Raptors and owls
    "3255": ("", "Black/Turkey Vulture", "Cathartidae sp.", "broad"),
    "3333": ("", "Unidentified Accipiter hawk", "Lophospiza/Aerospiza/Tachyspiza/Accipiter/Astur sp.", "exact"),
    "3340": ("NOGO", "Unspecified Northern Goshawk", "Astur gentilis/atricapillus", "exact"),
    "3341": ("AGOS", "American Goshawk", "Astur atricapillus", "exact"),
    "3380": ("", "Harlan's Hawk", "Buteo jamaicensis harlani", "exact"),
    "3451": ("", "Unidentified Buteo hawk", "Buteo sp.", "exact"),
    "3650": ("ABOW", "American Barn Owl", "Tyto furcata", "exact"),
    "3680": ("BAOW", "Barred Owl", "Strix varia", "exact"),
    "3690": ("USOW", "Unspecified Spotted Owl", "Strix occidentalis", "exact"),
    "3734": ("PURO", "Puerto Rican Owl", "Gymnasio nudipes", "exact"),
    # Woodpeckers and parakeets
    "3827": ("", "White-winged/Yellow-chevroned Parakeet", "Brotogeris versicolurus/chiriri", "exact"),
    "3920": ("", "Unidentified woodpecker", "Picidae sp.", "exact"),
    "4022": ("", "Unidentified sapsucker", "Sphyrapicus sp.", "exact"),
    "4120": ("YSFL", "Yellow-shafted Flicker", "Colaptes auratus auratus/luteus", "exact"),
    "4123": ("FLIN", "Flicker Intergrade", "Colaptes auratus luteus x cafer", "exact"),
    "4124": ("UNFL", "Unspecified Northern Flicker", "Colaptes auratus", "exact"),
    "4125": ("", "Yellow-shafted x Red-shafted Flicker", "Colaptes auratus luteus x cafer", "exact"),
    "4130": ("RSFL", "Red-shafted Flicker", "Colaptes auratus [cafer Group]", "exact"),
    # Flycatchers to crows
    "4447": ("", "Cassin's/Western Kingbird", "Tyrannus vociferans/verticalis", "exact"),
    "4462": ("", "Tropical/Couch's Kingbird", "Tyrannus melancholicus/couchii", "exact"),
    "4640": ("COFL", "Cordilleran Flycatcher", "Empidonax difficilis occidentalis/hellmayri", "exact"),
    "4641": ("PSFL", "Pacific-slope Flycatcher", "Empidonax difficilis [difficilis Group]", "exact"),
    "4642": ("", "Cordilleran/Pacific-slope Flycatcher", "Empidonax difficilis", "exact"),
    "4649": ("WEFL", "Western Flycatcher", "Empidonax difficilis", "exact"),
    "4665": ("", "Alder/Willow Flycatcher", "Empidonax alnorum/traillii", "exact"),
    "4669": ("TRFL", "Traill's Flycatcher", "Empidonax alnorum/traillii", "exact", "number not confirmed by the BBL"),
    "4679": ("", "Unidentified Empidonax flycatcher", "Empidonax sp.", "exact"),
    "4689": ("", "Hammond's/Dusky Flycatcher", "Empidonax hammondii/oberholseri", "exact"),
    "4722": ("SBEL", "Small-billed Elaenia", "Elaenia parvirostris", "exact"),
    "4810": ("UWSJ", "Unspecified Western Scrub-Jay", "Aphelocoma californica/woodhouseii", "exact"),
    "4865": ("", "Chihuahuan/Common Raven", "Corvus sp.", "broad"),
    "4881": ("", "American/Fish Crow", "Corvus brachyrhynchos/ossifragus", "exact"),
    "4882": ("", "American/Northwestern Crow", "Corvus brachyrhynchos", "exact"),
    "4890": ("", "Northwestern Crow", "Corvus brachyrhynchos caurinus", "exact"),
    "6270": ("WAVI", "Warbling Vireo", "Vireo gilvus/swainsoni", "exact", BEFORE),
    "6295": ("", "Cassin's/Blue-headed Vireo", "Vireo cassinii/solitarius", "exact"),
    "6296": ("", "Plumbeous/Cassin's Vireo", "Vireo cassinii/plumbeus", "exact"),
    # Swallows to waxwings
    "6122": ("", "Cave/Cliff Swallow", "Petrochelidon pyrrhonota/fulva", "exact"),
    "6185": ("", "Cedar/Bohemian Waxwing", "Bombycilla garrulus/cedrorum", "exact"),
    "7210": ("UHWR", "Unidentified House Wren", "avibase-46A74E57", "close", "the house wrens before the split"),
    "7211": ("NHWR", "Northern House Wren", "Troglodytes aedon", "exact"),
    "7240": ("SEWR", "Sedge Wren", "Cistothorus stellaris", "exact"),
    "7250": ("MAWR", "Marsh Wren", "Cistothorus paludicola/palustris", "exact", BEFORE),
    "7220": ("", "Pacific/Winter Wren", "Nannus pacificus/hiemalis", "exact"),
    "7315": ("", "Tufted/Black-crested Titmouse", "Baeolophus bicolor/atricristatus", "exact"),
    "7332": ("", "Oak/Juniper Titmouse", "Baeolophus inornatus/ridgwayi", "exact"),
    "7351": ("", "Unidentified western chickadee", "Poecile sp.", "broad"),
    "7352": ("", "Carolina/Black-capped Chickadee", "Poecile carolinensis/atricapillus", "exact"),
    "7353": ("", "Black-capped/Mountain Chickadee", "Poecile atricapillus/gambeli", "exact"),
    "7354": ("", "Black-capped/Boreal Chickadee", "Poecile sp.", "broad"),
    "7539": ("", "Blue-gray/Black-tailed Gnatcatcher", "Polioptila sp.", "broad"),
    # Finches, sparrows and blackbirds
    "4955": ("", "Bronzed/Brown-headed Cowbird", "Molothrus aeneus/ater", "exact"),
    "5012": ("", "Eastern/Western Meadowlark", "Sturnella neglecta/magna", "exact"),
    "5013": ("CHME", "Chihuahuan Meadowlark", "Sturnella lilianae", "exact"),
    "5077": ("", "Bullock's/Baltimore Oriole", "Icterus bullockii/galbula", "exact"),
    "5135": ("", "Boat-tailed/Great-tailed Grackle", "Quiscalus major/mexicanus", "exact"),
    "5195": ("", "Purple/Cassin's/House Finch", "Haemorhous sp.", "exact"),
    "5212": ("", "Cassia/Red Crossbill", "Loxia curvirostra/sinesciuris", "exact"),
    "5225": ("", "Red/White-winged Crossbill", "Loxia sp.", "broad"),
    "5270": ("HORE", "Hoary Redpoll", "Acanthis flammea hornemanni/exilipes", "exact"),
    "5275": ("", "Common/Hoary Redpoll", "Acanthis flammea [flammea Group/hornemanni/exilipes]", "exact"),
    "5276": ("REDP", "Redpoll", "Acanthis flammea", "exact"),
    "5280": ("CORE", "Common Redpoll", "Acanthis flammea flammea/rostrata", "exact"),
    "5499": ("USTP", "Unidentified Sharp-tailed Sparrow", "Ammospiza nelsoni/caudacuta", "exact"),
    "5540": ("UWCS", "Unspecified White-crowned Sparrow", "Zonotrichia leucophrys", "exact"),
    "5541": ("EWCS", "Eastern White-crowned Sparrow", "Zonotrichia leucophrys leucophrys", "exact"),
    "5546": ("MWCS", "Mountain White-crowned Sparrow", "Zonotrichia leucophrys oriantha", "exact"),
    "5547": ("PSWS", "Puget Sound White-crowned Sparrow", "Zonotrichia leucophrys pugetensis", "exact"),
    "5550": ("GWCS", "Gambel's White-crowned Sparrow", "Zonotrichia leucophrys gambelii", "exact"),
    "5560": ("NWCS", "Nuttall's White-crowned Sparrow", "Zonotrichia leucophrys nuttalli", "exact"),
    "5660": ("WWJU", "White-winged Junco", "Junco hyemalis aikeni", "exact"),
    "5670": ("SCJU", "Slate-colored Junco", "Junco hyemalis hyemalis/carolinensis", "exact"),
    "5671": ("ORJU", "Oregon Junco", "Junco hyemalis [oreganus Group]", "exact"),
    "5672": ("PSJU", "Pink-sided Junco", "Junco hyemalis mearnsi", "exact"),
    "5677": ("UDEJ", "Unspecified Dark-eyed Junco", "Junco hyemalis", "exact"),
    "5680": ("", "Pink-sided Junco", "Junco hyemalis mearnsi", "exact", "number of the Breeding Bird Survey; the BBL has 5672"),
    "5690": ("GHJU", "Gray-headed Junco", "Junco hyemalis caniceps", "exact"),
    "5740": ("", "Sagebrush/Bell's Sparrow", "Artemisiospiza nevadensis/belli", "exact"),
    "5871": ("", "Spotted/Eastern Towhee", "Pipilo maculatus/erythrophthalmus", "exact"),
    "5935": ("", "Northern Cardinal/Pyrrhuloxia", "Cardinalis cardinalis/sinuatus", "exact"),
    # Warblers
    "6412": ("BRWA", "Brewster's Warbler", "Vermivora chrysoptera x cyanoptera (F1 hybrid)", "exact"),
    "6413": ("LAWA", "Lawrence's Warbler", "Vermivora chrysoptera x cyanoptera (F2 backcross)", "exact"),
    "6520": ("YWAR", "Yellow Warbler", "Setophaga aestiva/petechia", "close", BEFORE),
    "6550": ("MYWA", "Myrtle Warbler", "Setophaga coronata coronata", "exact",
             "Memo 109 prints 6570, which is Magnolia Warbler"),
    "6556": ("UYRW", "Unspecified Yellow-rumped Warbler", "Setophaga coronata", "exact"),
    "6560": ("AUWA", "Audubon's Warbler", "Setophaga coronata auduboni", "exact"),
    "6685": ("", "Townsend's/Hermit Warbler", "Setophaga townsendi/occidentalis", "exact"),
    "6720": ("WPWA", "Western Palm Warbler", "Setophaga palmarum palmarum", "exact"),
    "6721": ("UPWA", "Unspecified Palm Warbler", "Setophaga palmarum", "exact"),
    "6729": ("YPWA", "Yellow Palm Warbler", "Setophaga palmarum hypochrysea", "exact"),
    # Names that the checklist writes in another way
    "0077": ("", "Unidentified loon", "Gavia sp.", "exact"),
    "1657": ("", "Unidentified scoter", "Melanitta sp.", "exact"),
    "3152": ("AFCD", "African Collared-Dove", "Streptopelia roseogrisea", "exact"),
    "3826": ("RCPA", "Red-crowned Parrot", "Amazona viridigenalis", "exact"),
    "5078": ("", "Bullock's x Baltimore Oriole hybrid", "Icterus bullockii x galbula", "exact"),
    "5390": ("MCLO", "McCown's Longspur", "Rhynchophanes mccownii", "exact"),
    "5986": ("", "Lazuli x Indigo Bunting hybrid", "Passerina amoena x cyanea", "exact"),
    "6686": ("", "Townsend's x Hermit Warbler hybrid", "Setophaga townsendi x occidentalis", "exact"),
    "6880": ("PARE", "Painted Redstart", "Myioborus pictus", "exact"),
    # Pacific islands
    "8546": ("KEGU", "Kelp Gull", "Larus dominicanus", "exact"),
    "8670": ("EWHO", "Eastern Wattled Honeyeater", "Foulehaio carunculatus", "exact"),
    "8680": ("MIMY", "Micronesian Myzomela", "Myzomela rubratra", "exact"),
    "8690": ("MRFA", "Micronesian Rufous Fantail", "Rhipidura versicolor", "exact"),
    "8790": ("POKI", "Pohnpei Kingfisher", "Todiramphus reichenbachii", "exact"),
    "8791": ("GUKI", "Guam Kingfisher", "Todiramphus cinnamominus", "exact"),
    "8880": ("MASW", "Mariana Swiftlet", "Aerodramus bartschi", "exact"),
    # The BBL also has codes for unknown birds
    "0000": ("", "Unidentified bird", "Aves sp.", "close", "number not confirmed by the BBL"),
}
# Alpha codes for which no number is known: code -> (name, scientific name in the checklist, match)
ALPHA = {
    "UNGO": ("Unidentified Goose", "Anatidae (goose sp.)", "exact"),
    "UNDU": ("Unidentified Duck", "Anatidae (duck sp.)", "exact"),
    "ATBR": ("Atlantic Brant", "Branta bernicla hrota", "exact"),
    "BLBR": ("Black Brant", "Branta bernicla nigricans", "exact"),
    "CCGO": ("Cackling/Canada Goose", "Branta hutchinsii/canadensis", "exact"),
    "ABMH": ("American Black Duck x Mallard hybrid", "Anas platyrhynchos x rubripes", "exact"),
    "EGWT": ("Eurasian Green-winged Teal", "Anas crecca crecca", "exact"),
    "BESW": ("Bewick's Swan", "Cygnus columbianus bewickii", "exact"),
    "WHSW": ("Whistling Swan", "Cygnus columbianus columbianus", "exact"),
    "GWHE": ("Great White Heron", "Ardea herodias occidentalis", "exact"),
    "HAGA": ("Hawaiian Gallinule", "Gallinula galeata sandvicensis", "exact"),
    "HAST": ("Hawaiian Stilt", "Himantopus mexicanus knudseni", "exact"),
    "LSAP": ("Lesser Sand-Plover", "Anarhynchus mongolus/atrifrons", "exact"),
    "UNDO": ("Unidentified Dowitcher", "Limnodromus griseus/scolopaceus", "exact"),
    "AHGU": ("American Herring Gull", "Larus smithsonianus", "exact"),
    "THGU": ("Thayer's Gull", "Larus glaucoides thayeri", "exact"),
    "KUGU": ("Kumlien's Gull", "Larus glaucoides kumlieni", "exact"),
    "TKGU": ("Thayer's/Kumlien's Gull", "Larus glaucoides thayeri/kumlieni", "exact"),
    "UNLG": ("Unidentified Larus Gull", "Larus sp.", "exact"),
    "HALH": ("Harlan's Hawk", "Buteo jamaicensis harlani", "exact"),
    "UAHA": ("Unidentified Accipiter Hawk", "Lophospiza/Aerospiza/Tachyspiza/Accipiter/Astur sp.", "exact"),
    "UNHA": ("Unidentified Hawk", "Accipitridae sp. (hawk sp.)", "exact"),
    "UNOW": ("Unidentified Owl", "Strigiformes sp.", "exact"),
    "UNHU": ("Unidentified Hummingbird", "Trochilidae sp.", "exact"),
    "USHU": ("Unidentified Selasphorus Hummingbird", "Selasphorus sp.", "exact"),
    "UNSA": ("Unidentified Sapsucker", "Sphyrapicus sp.", "exact"),
    "UNWO": ("Unidentified Woodpecker", "Picidae sp.", "exact"),
    "NFIN": ("Northern Flicker Intergrade", "Colaptes auratus luteus x cafer", "exact"),
    "UNPE": ("Unidentified Pewee", "Contopus sp.", "exact"),
    "UEFL": ("Unidentified Empidonax Flycatcher", "Empidonax sp.", "exact"),
    "SWFL": ("Southwestern Willow Flycatcher", "Empidonax traillii extimus", "exact"),
    "LBVI": ("Least Bell's Vireo", "Vireo bellii pusillus", "exact"),
    "SOVI": ("Solitary Vireo", "Vireo cassinii/solitarius/plumbeus", "exact"),
    "UNCR": ("Unidentified Crow", "Corvus sp. (crow sp.)", "exact"),
    "CBCC": ("Carolina x Black-capped Chickadee hybrid", "Poecile carolinensis x atricapillus", "exact"),
    "UPCH": ("Unidentified Poecile Chickadee", "Poecile sp.", "exact"),
    "UNSW": ("Unidentified Swallow", "Hirundinidae sp.", "exact"),
    "PWWR": ("Pacific/Winter Wren", "Nannus pacificus/hiemalis", "exact"),
    "UNWR": ("Unidentified Wren", "Troglodytidae sp.", "exact"),
    "UNTH": ("Unidentified Thrush", "Turdidae sp.", "exact"),
    "UHFI": ("Unidentified Haemorhous Finch", "Haemorhous sp.", "exact"),
    "CHRE": ("Common/Hoary Redpoll", "Acanthis flammea [flammea Group/hornemanni/exilipes]", "exact"),
    "LERE": ("Lesser Redpoll", "Acanthis flammea cabaret", "exact"),
    "RBJU": ("Red-backed Junco", "Junco hyemalis dorsalis", "exact"),
    "IPSP": ("Ipswich Sparrow", "Passerculus sandwichensis princeps", "exact"),
    "SAGS": ("Sage Sparrow", "Artemisiospiza nevadensis/belli", "exact"),
    "RSTO": ("Rufous-sided Towhee", "Pipilo maculatus/erythrophthalmus", "exact"),
    "UNSP": ("Unidentified Sparrow", "Passerellidae sp.", "exact"),
    "EWME": ("Eastern/Western Meadowlark", "Sturnella neglecta/magna", "exact"),
    "UNBL": ("Unidentified Blackbird", "Icteridae sp.", "exact"),
    "UNWA": ("Unidentified Warbler", "Parulidae sp.", "exact"),
    "UPTA": ("Unidentified Piranga Tanager", "Piranga sp.", "exact"),
    "UNBI": ("Unidentified Bird", "Aves sp.", "exact"),
}
# Alpha codes that the BBL replaced, or does not use -> number of the code to use.
OLD_ALPHA = {
    "BNOW": "3650", "BDOW": "3680", "SPOW": "3690", "CAEG": "2001", "AUSH": "0920", "LRSP": "2790",
    "MAGU": "0391", "UNRE": "5276", "STSP": "5499", "HOWR": "7210", "MGSW": "8880", "WAHO": "8670",
    "RUFA": "8690", "MICK": "8790", "GMKI": "8791", "MEGU": "0550", "BTGU": "0542", "CRTE": "0652",
    "SHAL": "0823", "FATE": "1371", "CACG": "1722", "PRSO": "3734", "WESJ": "4810", "SBBG": "8546",
    "MIMO": "8680",
    # The code of the Institute for Bird Populations, which differs
    "YEWA": "6520",
}


def alpha_rule(name):
    """The code that the first letters of an English name give."""
    words = re.split(r"[ -]", re.sub(r"['’]", "", name))
    parts = {1: [4], 2: [2, 2], 3: [1, 1, 2]}.get(len(words), [1, 1, 1, 1])
    return "".join(w[:n] for w, n in zip(words, parts)).upper()


def plain(name):
    """A name without what lists write in different ways."""
    name = re.sub(r"\(.*?\)|unid\.|^hybrid ", "", name.lower())
    return re.sub(r"[^a-z/]", "", name)


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def build(checklist, bbs):
    concepts = {r["scientific name"]: r["taxon concept ID"] for r in checklist if r["taxon concept ID"]}
    english = {plain(r["English name"]): r for r in checklist if r["category"] in ("species", "hybrid", "slash")}
    rows = {}
    missing = []

    def add(code, avibase_id, match, note):
        if code and code not in rows:
            rows[code] = {"code": code, "avibase_id": avibase_id, "match": match, "note": note}

    for number, (alpha, name, concept, match, *comment) in BBL.items():
        avibase_id = concept if concept.startswith("avibase-") else concepts.get(concept)
        if not avibase_id:
            missing.append((number, name, concept))
            continue
        note = "; ".join([name, *comment])
        add(number, avibase_id, match, note)
        add(alpha, avibase_id, match, note)
    for alpha, (name, concept, match) in ALPHA.items():
        if concept not in concepts:
            missing.append((alpha, name, concept))
            continue
        add(alpha, concepts[concept], match, f"{name}; {SURVEY}")
    # Alpha codes of names that the list gives a second time, without a number
    alphas = {r["English_Common_Name"]: r["AOU4"] for r in bbs if r["AOU4"] != "NA"}
    used = set(alphas.values()) | set(rows)
    listed = []
    for r in bbs:
        # Numbers of five digits are only those of the survey
        number = r["AOU"].zfill(4) if r["AOU"] != "NA" and len(r["AOU"]) < 5 else ""
        if number in BBL:
            continue
        name = r["English_Common_Name"]
        species = english.get(plain(name))
        if not species:
            # Another name or a species split since: a number must be in BBL, a rare alpha code is left out
            if number:
                missing.append((number, r["AOU4"], name, r["Scientific_Name"]))
            continue
        avibase_id = species["taxon concept ID"]
        listed.append((number, alphas.get(name, ""), avibase_id, name, bool(number)))
    listed.sort(key=lambda x: not x[4])
    for number, alpha, avibase_id, name, _ in listed:
        add(number, avibase_id, "exact", name)
        if not alpha and number and alpha_rule(name) not in used:
            alpha = alpha_rule(name)
            add(alpha, avibase_id, "exact", f"{name}; code made from the name")
        elif number:
            add(alpha, avibase_id, "exact", name)
        else:
            add(alpha, avibase_id, "exact", f"{name}; {SURVEY}")
    for alpha, number in OLD_ALPHA.items():
        if number in rows:
            row = rows[number]
            rows[alpha] = {**row, "code": alpha, "note": f"{row['note'].split(';')[0]}; replaced or other code"}
    return sorted(rows.values(), key=lambda r: (not r["code"].isdigit(), r["code"])), missing


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--checklist", required=True)
    parser.add_argument("--bbs", required=True, help="species list of the Breeding Bird Survey")
    args = parser.parse_args()
    rows, missing = build(read(args.checklist), read(args.bbs))
    with open(TARGET, "w", newline="") as fh:
        writer = csv.DictWriter(fh, ["code", "avibase_id", "match", "note"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} codes written, {len(missing)} without a concept")
    for item in missing:
        print("  ", *item)


if __name__ == "__main__":
    main()
