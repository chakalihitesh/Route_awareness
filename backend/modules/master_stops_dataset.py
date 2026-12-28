"""
Master Bus Stop & Boarding Point Dataset for Andhra Pradesh, Tamil Nadu, and Telangana.
Structured based on official VBUS dataset with complete coordinates and region metadata.
"""

from typing import List, Dict, Any, Optional
import math

MASTER_STOPS_DATASET: List[Dict[str, Any]] = [
    # --- ANDHRA PRADESH ---
    # Ananthapuramu
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Anantapur", "stop_name": "APSRTC Bus Stand", "lat": 14.6819, "lng": 77.6006},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Anantapur", "stop_name": "Raju Road", "lat": 14.6780, "lng": 77.5950},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Anantapur", "stop_name": "Thapovanam Circle", "lat": 14.6620, "lng": 77.6080},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Anantapur", "stop_name": "Rudrampeta Bypass", "lat": 14.6550, "lng": 77.6150},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Anantapur", "stop_name": "Saptagiri Circle", "lat": 14.6860, "lng": 77.5990},

    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Gooty", "stop_name": "APSRTC Bus Stand", "lat": 15.1176, "lng": 77.6322},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Gooty", "stop_name": "Gooty Railway Station", "lat": 15.1220, "lng": 77.6400},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Gooty", "stop_name": "Gooty Fort Road", "lat": 15.1150, "lng": 77.6280},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Gooty", "stop_name": "Gooty Bypass", "lat": 15.1100, "lng": 77.6450},

    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Guntakal", "stop_name": "APSRTC Bus Stand", "lat": 15.1687, "lng": 77.3752},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Guntakal", "stop_name": "Railway Station Road", "lat": 15.1720, "lng": 77.3680},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Guntakal", "stop_name": "Main Road", "lat": 15.1660, "lng": 77.3790},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Guntakal", "stop_name": "Guntakal Bypass", "lat": 15.1600, "lng": 77.3850},

    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Kalyandurg", "stop_name": "APSRTC Bus Stand", "lat": 14.5492, "lng": 77.1064},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Kalyandurg", "stop_name": "Kalyandurgam Bypass", "lat": 14.5530, "lng": 77.1120},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Kalyandurg", "stop_name": "Main Road", "lat": 14.5470, "lng": 77.1030},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Kalyandurg", "stop_name": "Market Road", "lat": 14.5485, "lng": 77.1080},

    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Tadipatri", "stop_name": "APSRTC Bus Stand", "lat": 14.9100, "lng": 78.0100},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Tadipatri", "stop_name": "Railway Station Road", "lat": 14.9150, "lng": 78.0150},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Tadipatri", "stop_name": "Main Road", "lat": 14.9080, "lng": 78.0050},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Tadipatri", "stop_name": "Tadipatri Bypass", "lat": 14.9000, "lng": 78.0200},

    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Uravakonda", "stop_name": "APSRTC Bus Stand", "lat": 14.9472, "lng": 77.2644},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Uravakonda", "stop_name": "Main Road", "lat": 14.9450, "lng": 77.2620},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Uravakonda", "stop_name": "Bypass Road", "lat": 14.9500, "lng": 77.2680},
    {"state": "Andhra Pradesh", "district": "Ananthapuramu", "city": "Uravakonda", "stop_name": "Market Road", "lat": 14.9460, "lng": 77.2650},

    # Anakapalli
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Anakapalle", "stop_name": "APSRTC Bus Stand", "lat": 17.6896, "lng": 83.0024},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Anakapalle", "stop_name": "Anakapalle Bypass", "lat": 17.6950, "lng": 83.0100},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Anakapalle", "stop_name": "Chodavaram Road", "lat": 17.6920, "lng": 82.9950},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Anakapalle", "stop_name": "Railway Station Road", "lat": 17.6870, "lng": 83.0060},

    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Narsipatnam", "stop_name": "APSRTC Bus Stand", "lat": 17.6713, "lng": 82.6139},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Narsipatnam", "stop_name": "Narsipatnam Main Road", "lat": 17.6730, "lng": 82.6160},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Narsipatnam", "stop_name": "Ravikamatham Road", "lat": 17.6750, "lng": 82.6100},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Narsipatnam", "stop_name": "Narsipatnam Bypass", "lat": 17.6680, "lng": 82.6200},

    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Chodavaram", "stop_name": "APSRTC Bus Stand", "lat": 17.8300, "lng": 82.9300},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Chodavaram", "stop_name": "Main Road", "lat": 17.8320, "lng": 82.9320},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Chodavaram", "stop_name": "Anakapalle Road", "lat": 17.8280, "lng": 82.9350},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Chodavaram", "stop_name": "Madugula Road", "lat": 17.8350, "lng": 82.9250},

    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Nakkapalle", "stop_name": "Nakkapalle Bus Stop", "lat": 17.3800, "lng": 82.5300},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Nakkapalle", "stop_name": "Addaroad", "lat": 17.3750, "lng": 82.5250},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Nakkapalle", "stop_name": "NH16 Junction", "lat": 17.3850, "lng": 82.5350},
    {"state": "Andhra Pradesh", "district": "Anakapalli", "city": "Nakkapalle", "stop_name": "Main Road", "lat": 17.3810, "lng": 82.5280},

    # Visakhapatnam
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Visakhapatnam", "stop_name": "Dwaraka Bus Station", "lat": 17.7291, "lng": 83.3087},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Visakhapatnam", "stop_name": "Maddilapalem", "lat": 17.7378, "lng": 83.3228},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Visakhapatnam", "stop_name": "Gajuwaka", "lat": 17.6896, "lng": 83.2104},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Visakhapatnam", "stop_name": "Simhachalam", "lat": 17.7667, "lng": 83.2500},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Visakhapatnam", "stop_name": "NAD Junction", "lat": 17.7420, "lng": 83.2530},

    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Gajuwaka", "stop_name": "Gajuwaka Bus Stop", "lat": 17.6896, "lng": 83.2104},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Gajuwaka", "stop_name": "Old Gajuwaka", "lat": 17.6910, "lng": 83.2130},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Gajuwaka", "stop_name": "Scindia Road Junction", "lat": 17.6850, "lng": 83.2200},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Gajuwaka", "stop_name": "Steel Plant Road", "lat": 17.6800, "lng": 83.2000},

    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Simhachalam", "stop_name": "Simhachalam Bus Stop", "lat": 17.7667, "lng": 83.2500},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Simhachalam", "stop_name": "Simhachalam Temple Road", "lat": 17.7700, "lng": 83.2450},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Simhachalam", "stop_name": "Gopalapatnam", "lat": 17.7550, "lng": 83.2400},
    {"state": "Andhra Pradesh", "district": "Visakhapatnam", "city": "Simhachalam", "stop_name": "Adavivaram", "lat": 17.7750, "lng": 83.2550},

    # NTR (Vijayawada)
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Vijayawada", "stop_name": "Pandit Nehru Bus Station (PNBS)", "lat": 16.5062, "lng": 80.6231},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Vijayawada", "stop_name": "Autonagar", "lat": 16.4950, "lng": 80.6600},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Vijayawada", "stop_name": "Benz Circle", "lat": 16.5012, "lng": 80.6482},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Vijayawada", "stop_name": "Ramavarappadu Ring Road", "lat": 16.5180, "lng": 80.6650},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Vijayawada", "stop_name": "Kanuru", "lat": 16.4880, "lng": 80.6800},

    {"state": "Andhra Pradesh", "district": "NTR", "city": "Gannavaram", "stop_name": "APSRTC Bus Stop", "lat": 16.5410, "lng": 80.8030},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Gannavaram", "stop_name": "Airport Road", "lat": 16.5350, "lng": 80.7950},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Gannavaram", "stop_name": "Gannavaram Centre", "lat": 16.5430, "lng": 80.8060},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Gannavaram", "stop_name": "NH16 Junction", "lat": 16.5480, "lng": 80.8120},

    {"state": "Andhra Pradesh", "district": "NTR", "city": "Jaggaiahpeta", "stop_name": "APSRTC Bus Stand", "lat": 16.8920, "lng": 80.0980},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Jaggaiahpeta", "stop_name": "Main Road", "lat": 16.8900, "lng": 80.0950},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Jaggaiahpeta", "stop_name": "NH65 Junction", "lat": 16.8960, "lng": 80.1050},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Jaggaiahpeta", "stop_name": "Vatsavai Road", "lat": 16.8940, "lng": 80.0920},

    {"state": "Andhra Pradesh", "district": "NTR", "city": "Tiruvuru", "stop_name": "APSRTC Bus Stand", "lat": 17.1160, "lng": 80.6120},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Tiruvuru", "stop_name": "Main Road", "lat": 17.1140, "lng": 80.6100},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Tiruvuru", "stop_name": "Vissannapeta Road", "lat": 17.1180, "lng": 80.6150},
    {"state": "Andhra Pradesh", "district": "NTR", "city": "Tiruvuru", "stop_name": "Nuzvid Road", "lat": 17.1120, "lng": 80.6080},

    # Guntur
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Guntur", "stop_name": "Guntur Bus Station", "lat": 16.3067, "lng": 80.4365},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Guntur", "stop_name": "NTR Bus Station Area", "lat": 16.3090, "lng": 80.4380},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Guntur", "stop_name": "Lakshmipuram", "lat": 16.2980, "lng": 80.4280},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Guntur", "stop_name": "Nallapadu Road", "lat": 16.2900, "lng": 80.4100},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Guntur", "stop_name": "Autonagar", "lat": 16.3150, "lng": 80.4500},

    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Mangalagiri", "stop_name": "APSRTC Bus Stand", "lat": 16.4400, "lng": 80.5600},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Mangalagiri", "stop_name": "Mangalagiri Main Road", "lat": 16.4420, "lng": 80.5620},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Mangalagiri", "stop_name": "NRI Hospital Junction", "lat": 16.4350, "lng": 80.5500},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Mangalagiri", "stop_name": "NH16 Junction", "lat": 16.4480, "lng": 80.5700},

    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Tenali", "stop_name": "APSRTC Bus Stand", "lat": 16.2430, "lng": 80.6400},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Tenali", "stop_name": "Railway Station Road", "lat": 16.2450, "lng": 80.6450},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Tenali", "stop_name": "Main Road", "lat": 16.2410, "lng": 80.6380},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Tenali", "stop_name": "Angalakuduru Road", "lat": 16.2480, "lng": 80.6320},

    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Ponnur", "stop_name": "APSRTC Bus Stand", "lat": 16.0660, "lng": 80.5500},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Ponnur", "stop_name": "Main Road", "lat": 16.0640, "lng": 80.5480},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Ponnur", "stop_name": "Bapatla Road", "lat": 16.0600, "lng": 80.5420},
    {"state": "Andhra Pradesh", "district": "Guntur", "city": "Ponnur", "stop_name": "Guntur Road", "lat": 16.0700, "lng": 80.5550},

    # Krishna
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Machilipatnam", "stop_name": "APSRTC Bus Stand", "lat": 16.1870, "lng": 81.1380},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Machilipatnam", "stop_name": "Main Road", "lat": 16.1850, "lng": 81.1350},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Machilipatnam", "stop_name": "Konakanchi Road", "lat": 16.1900, "lng": 81.1400},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Machilipatnam", "stop_name": "Chilakalapudi", "lat": 16.1950, "lng": 81.1450},

    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Gudivada", "stop_name": "APSRTC Bus Stand", "lat": 16.4410, "lng": 80.9920},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Gudivada", "stop_name": "Railway Station Road", "lat": 16.4430, "lng": 80.9950},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Gudivada", "stop_name": "Eluru Road", "lat": 16.4460, "lng": 80.9980},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Gudivada", "stop_name": "Vijayawada Road", "lat": 16.4380, "lng": 80.9880},

    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Vuyyuru", "stop_name": "APSRTC Bus Stand", "lat": 16.3680, "lng": 80.8430},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Vuyyuru", "stop_name": "Main Road", "lat": 16.3660, "lng": 80.8410},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Vuyyuru", "stop_name": "Vijayawada Road", "lat": 16.3720, "lng": 80.8400},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Vuyyuru", "stop_name": "Machilipatnam Road", "lat": 16.3640, "lng": 80.8480},

    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Pamarru", "stop_name": "APSRTC Bus Stand", "lat": 16.3260, "lng": 80.9630},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Pamarru", "stop_name": "Main Road", "lat": 16.3240, "lng": 80.9610},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Pamarru", "stop_name": "Vijayawada Road", "lat": 16.3300, "lng": 80.9580},
    {"state": "Andhra Pradesh", "district": "Krishna", "city": "Pamarru", "stop_name": "Machilipatnam Road", "lat": 16.3220, "lng": 80.9680},

    # Kakinada
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Kakinada", "stop_name": "APSRTC Bus Stand", "lat": 16.9891, "lng": 82.2475},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Kakinada", "stop_name": "Jagannaickpur", "lat": 16.9750, "lng": 82.2400},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Kakinada", "stop_name": "Sarpavaram Junction", "lat": 17.0050, "lng": 82.2550},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Kakinada", "stop_name": "Bhanugudi Junction", "lat": 16.9830, "lng": 82.2430},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Kakinada", "stop_name": "Cinema Road", "lat": 16.9870, "lng": 82.2460},

    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Annavaram", "stop_name": "APSRTC Bus Stand", "lat": 17.2800, "lng": 82.4000},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Annavaram", "stop_name": "Annavaram Railway Station", "lat": 17.2830, "lng": 82.4050},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Annavaram", "stop_name": "NH16 Junction", "lat": 17.2750, "lng": 82.3950},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Annavaram", "stop_name": "Temple Road", "lat": 17.2850, "lng": 82.4020},

    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Tuni", "stop_name": "APSRTC Bus Stand", "lat": 17.3530, "lng": 82.5480},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Tuni", "stop_name": "Railway Station Road", "lat": 17.3550, "lng": 82.5510},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Tuni", "stop_name": "NH16 Junction", "lat": 17.3500, "lng": 82.5420},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Tuni", "stop_name": "Main Road", "lat": 17.3520, "lng": 82.5460},

    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Samarlakota", "stop_name": "APSRTC Bus Stand", "lat": 17.0510, "lng": 82.1640},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Samarlakota", "stop_name": "Railway Station Road", "lat": 17.0530, "lng": 82.1670},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Samarlakota", "stop_name": "Main Road", "lat": 17.0490, "lng": 82.1620},
    {"state": "Andhra Pradesh", "district": "Kakinada", "city": "Samarlakota", "stop_name": "Kakinada Road", "lat": 17.0450, "lng": 82.1700},

    # East Godavari
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Rajahmundry", "stop_name": "APSRTC Bus Station", "lat": 17.0005, "lng": 81.8040},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Rajahmundry", "stop_name": "Morampudi Junction", "lat": 17.0120, "lng": 81.8150},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Rajahmundry", "stop_name": "Kotipalli Bus Stop", "lat": 16.9920, "lng": 81.7950},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Rajahmundry", "stop_name": "Danavaipeta", "lat": 17.0050, "lng": 81.8010},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Rajahmundry", "stop_name": "Bommuru", "lat": 16.9800, "lng": 81.8200},

    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Ravulapalem", "stop_name": "APSRTC Bus Stand", "lat": 16.7480, "lng": 81.8430},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Ravulapalem", "stop_name": "NH216 Junction", "lat": 16.7520, "lng": 81.8480},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Ravulapalem", "stop_name": "Main Road", "lat": 16.7460, "lng": 81.8400},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Ravulapalem", "stop_name": "Kothapeta Road", "lat": 16.7420, "lng": 81.8500},

    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Gokavaram", "stop_name": "APSRTC Bus Stand", "lat": 17.2350, "lng": 81.8720},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Gokavaram", "stop_name": "Main Road", "lat": 17.2330, "lng": 81.8700},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Gokavaram", "stop_name": "Rajahmundry Road", "lat": 17.2280, "lng": 81.8650},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Gokavaram", "stop_name": "Rampachodavaram Road", "lat": 17.2400, "lng": 81.8780},

    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Kovvur", "stop_name": "APSRTC Bus Stand", "lat": 17.0170, "lng": 81.7280},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Kovvur", "stop_name": "Railway Station Road", "lat": 17.0200, "lng": 81.7320},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Kovvur", "stop_name": "Main Road", "lat": 17.0150, "lng": 81.7250},
    {"state": "Andhra Pradesh", "district": "East Godavari", "city": "Kovvur", "stop_name": "Rajahmundry Road", "lat": 17.0120, "lng": 81.7350},

    # West Godavari
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Bhimavaram", "stop_name": "APSRTC Bus Stand", "lat": 16.5449, "lng": 81.5212},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Bhimavaram", "stop_name": "Undi Road", "lat": 16.5480, "lng": 81.5250},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Bhimavaram", "stop_name": "Juvvalapalem Road", "lat": 16.5400, "lng": 81.5180},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Bhimavaram", "stop_name": "Tanuku Road", "lat": 16.5520, "lng": 81.5300},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Bhimavaram", "stop_name": "Palakollu Road", "lat": 16.5380, "lng": 81.5150},

    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Palakollu", "stop_name": "APSRTC Bus Stand", "lat": 16.5190, "lng": 81.7320},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Palakollu", "stop_name": "Main Road", "lat": 16.5170, "lng": 81.7300},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Palakollu", "stop_name": "Narsapur Road", "lat": 16.5120, "lng": 81.7380},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Palakollu", "stop_name": "Bhimavaram Road", "lat": 16.5230, "lng": 81.7250},

    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Narsapuram", "stop_name": "APSRTC Bus Stand", "lat": 16.4360, "lng": 81.6980},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Narsapuram", "stop_name": "Main Road", "lat": 16.4340, "lng": 81.6950},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Narsapuram", "stop_name": "Palakollu Road", "lat": 16.4400, "lng": 81.6920},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Narsapuram", "stop_name": "Mogaltur Road", "lat": 16.4300, "lng": 81.7050},

    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Tanuku", "stop_name": "APSRTC Bus Stand", "lat": 16.7530, "lng": 81.6780},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Tanuku", "stop_name": "Railway Station Road", "lat": 16.7560, "lng": 81.6820},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Tanuku", "stop_name": "Main Road", "lat": 16.7510, "lng": 81.6750},
    {"state": "Andhra Pradesh", "district": "West Godavari", "city": "Tanuku", "stop_name": "Bhimavaram Road", "lat": 16.7480, "lng": 81.6700},

    # Eluru
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Eluru", "stop_name": "APSRTC Bus Stand", "lat": 16.7107, "lng": 81.0952},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Eluru", "stop_name": "Eluru OBS", "lat": 16.7120, "lng": 81.0980},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Eluru", "stop_name": "Powerpet", "lat": 16.7050, "lng": 81.0880},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Eluru", "stop_name": "Sanivarapupeta Road", "lat": 16.7180, "lng": 81.1050},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Eluru", "stop_name": "NH16 Junction", "lat": 16.7250, "lng": 81.1150},

    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Jangareddygudem", "stop_name": "APSRTC Bus Stand", "lat": 17.1230, "lng": 81.2930},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Jangareddygudem", "stop_name": "Main Road", "lat": 17.1210, "lng": 81.2910},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Jangareddygudem", "stop_name": "Eluru Road", "lat": 17.1180, "lng": 81.2880},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Jangareddygudem", "stop_name": "Buttaigudem Road", "lat": 17.1280, "lng": 81.2980},

    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Nuziveedu", "stop_name": "APSRTC Bus Stand", "lat": 16.7860, "lng": 80.8460},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Nuziveedu", "stop_name": "Main Road", "lat": 16.7840, "lng": 80.8440},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Nuziveedu", "stop_name": "Vijayawada Road", "lat": 16.7800, "lng": 80.8400},
    {"state": "Andhra Pradesh", "district": "Eluru", "city": "Nuziveedu", "stop_name": "Hanuman Junction Road", "lat": 16.7900, "lng": 80.8520},

    # Srikakulam
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Srikakulam", "stop_name": "APSRTC Bus Stand", "lat": 18.2969, "lng": 83.8968},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Srikakulam", "stop_name": "Seven Roads Junction", "lat": 18.2990, "lng": 83.9000},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Srikakulam", "stop_name": "GT Road", "lat": 18.2940, "lng": 83.8920},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Srikakulam", "stop_name": "Day & Night Junction", "lat": 18.3020, "lng": 83.9050},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Srikakulam", "stop_name": "Palakonda Road", "lat": 18.3050, "lng": 83.8900},

    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Palasa", "stop_name": "APSRTC Bus Stand", "lat": 18.7710, "lng": 84.4170},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Palasa", "stop_name": "Railway Station Road", "lat": 18.7740, "lng": 84.4200},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Palasa", "stop_name": "NH16 Junction", "lat": 18.7680, "lng": 84.4100},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Palasa", "stop_name": "Kasibugga", "lat": 18.7620, "lng": 84.4050},

    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Tekkali", "stop_name": "APSRTC Bus Stand", "lat": 18.6180, "lng": 84.2340},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Tekkali", "stop_name": "Main Road", "lat": 18.6160, "lng": 84.2320},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Tekkali", "stop_name": "NH16 Junction", "lat": 18.6220, "lng": 84.2400},
    {"state": "Andhra Pradesh", "district": "Srikakulam", "city": "Tekkali", "stop_name": "Palasa Road", "lat": 18.6250, "lng": 84.2450},

    # Vizianagaram
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Vizianagaram", "stop_name": "APSRTC Bus Stand", "lat": 18.1124, "lng": 83.3956},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Vizianagaram", "stop_name": "RTC Complex", "lat": 18.1140, "lng": 83.3980},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Vizianagaram", "stop_name": "Three Lamps Junction", "lat": 18.1090, "lng": 83.3920},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Vizianagaram", "stop_name": "Railway Station Road", "lat": 18.1180, "lng": 83.4020},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Vizianagaram", "stop_name": "Nellimarla Road", "lat": 18.1250, "lng": 83.4150},

    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Salur", "stop_name": "APSRTC Bus Stand", "lat": 18.5270, "lng": 83.2080},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Salur", "stop_name": "Main Road", "lat": 18.5250, "lng": 83.2060},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Salur", "stop_name": "Parvathipuram Road", "lat": 18.5320, "lng": 83.2120},
    {"state": "Andhra Pradesh", "district": "Vizianagaram", "city": "Salur", "stop_name": "Vizianagaram Road", "lat": 18.5200, "lng": 83.2000},

    # Parvathipuram Manyam
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Parvathipuram", "stop_name": "APSRTC Bus Stand", "lat": 18.7770, "lng": 83.4280},
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Parvathipuram", "stop_name": "Railway Station Road", "lat": 18.7800, "lng": 83.4320},
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Parvathipuram", "stop_name": "Main Road", "lat": 18.7750, "lng": 83.4250},
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Parvathipuram", "stop_name": "Salur Road", "lat": 18.7700, "lng": 83.4200},

    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Palakonda", "stop_name": "APSRTC Bus Stand", "lat": 18.6010, "lng": 83.7540},
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Palakonda", "stop_name": "Main Road", "lat": 18.5990, "lng": 83.7520},
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Palakonda", "stop_name": "Rajam Road", "lat": 18.5950, "lng": 83.7480},
    {"state": "Andhra Pradesh", "district": "Parvathipuram Manyam", "city": "Palakonda", "stop_name": "Kotturu Road", "lat": 18.6050, "lng": 83.7600},

    # Alluri Sitharama Raju
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Paderu", "stop_name": "APSRTC Bus Stand", "lat": 18.0820, "lng": 82.6620},
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Paderu", "stop_name": "Main Road", "lat": 18.0800, "lng": 82.6600},
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Paderu", "stop_name": "Araku Road", "lat": 18.0860, "lng": 82.6680},
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Paderu", "stop_name": "Visakhapatnam Road", "lat": 18.0750, "lng": 82.6550},

    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Araku", "stop_name": "APSRTC Bus Stand", "lat": 18.3270, "lng": 82.8820},
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Araku", "stop_name": "Railway Station Road", "lat": 18.3300, "lng": 82.8860},
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Araku", "stop_name": "Main Road", "lat": 18.3250, "lng": 82.8800},
    {"state": "Andhra Pradesh", "district": "Alluri Sitharama Raju", "city": "Araku", "stop_name": "Tourism Road", "lat": 18.3350, "lng": 82.8900},

    # Konaseema
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Amalapuram", "stop_name": "APSRTC Bus Stand", "lat": 16.5787, "lng": 82.0061},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Amalapuram", "stop_name": "Clock Tower", "lat": 16.5810, "lng": 82.0080},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Amalapuram", "stop_name": "Main Road", "lat": 16.5760, "lng": 82.0030},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Amalapuram", "stop_name": "Kakinada Road", "lat": 16.5850, "lng": 82.0150},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Amalapuram", "stop_name": "Ravulapalem Road", "lat": 16.5700, "lng": 81.9950},

    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Razole", "stop_name": "APSRTC Bus Stand", "lat": 16.4800, "lng": 81.8330},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Razole", "stop_name": "Main Road", "lat": 16.4780, "lng": 81.8310},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Razole", "stop_name": "Amalapuram Road", "lat": 16.4850, "lng": 81.8400},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Razole", "stop_name": "Malkipuram Road", "lat": 16.4750, "lng": 81.8250},

    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Ramachandrapuram", "stop_name": "APSRTC Bus Stand", "lat": 16.8500, "lng": 82.0200},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Ramachandrapuram", "stop_name": "Main Road", "lat": 16.8480, "lng": 82.0180},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Ramachandrapuram", "stop_name": "Kakinada Road", "lat": 16.8550, "lng": 82.0250},
    {"state": "Andhra Pradesh", "district": "Konaseema", "city": "Ramachandrapuram", "stop_name": "Draksharam Road", "lat": 16.8420, "lng": 82.0120},

    # Palnadu
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Chilakaluripeta", "stop_name": "APSRTC Bus Stand", "lat": 16.0890, "lng": 80.1670},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Chilakaluripeta", "stop_name": "NH16 Junction", "lat": 16.0920, "lng": 80.1720},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Chilakaluripeta", "stop_name": "Main Road", "lat": 16.0870, "lng": 80.1650},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Chilakaluripeta", "stop_name": "Guntur Road", "lat": 16.0950, "lng": 80.1780},

    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Narasaraopeta", "stop_name": "APSRTC Bus Stand", "lat": 16.2350, "lng": 80.0500},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Narasaraopeta", "stop_name": "Main Road", "lat": 16.2330, "lng": 80.0480},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Narasaraopeta", "stop_name": "Vinukonda Road", "lat": 16.2280, "lng": 80.0420},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Narasaraopeta", "stop_name": "Guntur Road", "lat": 16.2400, "lng": 80.0580},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Narasaraopeta", "stop_name": "Sattenapalle Road", "lat": 16.2450, "lng": 80.0520},

    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Piduguralla", "stop_name": "APSRTC Bus Stand", "lat": 16.4830, "lng": 79.8850},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Piduguralla", "stop_name": "Main Road", "lat": 16.4810, "lng": 79.8830},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Piduguralla", "stop_name": "Guntur Road", "lat": 16.4870, "lng": 79.8900},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Piduguralla", "stop_name": "Macherla Road", "lat": 16.4780, "lng": 79.8780},

    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Macherla", "stop_name": "APSRTC Bus Stand", "lat": 16.4780, "lng": 79.4320},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Macherla", "stop_name": "Main Road", "lat": 16.4760, "lng": 79.4300},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Macherla", "stop_name": "Piduguralla Road", "lat": 16.4820, "lng": 79.4380},
    {"state": "Andhra Pradesh", "district": "Palnadu", "city": "Macherla", "stop_name": "Nagarjuna Sagar Road", "lat": 16.4850, "lng": 79.4250},

    # Bapatla
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Bapatla", "stop_name": "APSRTC Bus Stand", "lat": 15.9045, "lng": 80.4673},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Bapatla", "stop_name": "Railway Station Road", "lat": 15.9070, "lng": 80.4700},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Bapatla", "stop_name": "Main Road", "lat": 15.9020, "lng": 80.4650},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Bapatla", "stop_name": "Chirala Road", "lat": 15.8980, "lng": 80.4600},

    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Chirala", "stop_name": "APSRTC Bus Stand", "lat": 15.8246, "lng": 80.3521},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Chirala", "stop_name": "Clock Tower", "lat": 15.8270, "lng": 80.3550},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Chirala", "stop_name": "Main Road", "lat": 15.8220, "lng": 80.3500},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Chirala", "stop_name": "Bapatla Road", "lat": 15.8300, "lng": 80.3600},

    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Addanki", "stop_name": "APSRTC Bus Stand", "lat": 15.8110, "lng": 79.9770},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Addanki", "stop_name": "Main Road", "lat": 15.8090, "lng": 79.9750},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Addanki", "stop_name": "Ongole Road", "lat": 15.8040, "lng": 79.9700},
    {"state": "Andhra Pradesh", "district": "Bapatla", "city": "Addanki", "stop_name": "Bapatla Road", "lat": 15.8150, "lng": 79.9820},

    # Prakasam
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Ongole", "stop_name": "APSRTC Bus Stand", "lat": 15.5057, "lng": 80.0499},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Ongole", "stop_name": "Kurnool Road", "lat": 15.5080, "lng": 80.0420},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Ongole", "stop_name": "Trunk Road", "lat": 15.5020, "lng": 80.0520},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Ongole", "stop_name": "Ramnagar", "lat": 15.5150, "lng": 80.0600},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Ongole", "stop_name": "NH16 Junction", "lat": 15.5200, "lng": 80.0650},

    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Kandukur", "stop_name": "APSRTC Bus Stand", "lat": 15.2160, "lng": 79.9070},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Kandukur", "stop_name": "Main Road", "lat": 15.2140, "lng": 79.9050},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Kandukur", "stop_name": "Nellore Road", "lat": 15.2100, "lng": 79.9000},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Kandukur", "stop_name": "Ongole Road", "lat": 15.2220, "lng": 79.9120},

    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Markapur", "stop_name": "APSRTC Bus Stand", "lat": 15.7350, "lng": 79.2700},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Markapur", "stop_name": "Railway Station Road", "lat": 15.7380, "lng": 79.2750},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Markapur", "stop_name": "Main Road", "lat": 15.7330, "lng": 79.2680},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Markapur", "stop_name": "Giddaluru Road", "lat": 15.7280, "lng": 79.2600},

    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Giddaluru", "stop_name": "APSRTC Bus Stand", "lat": 15.3780, "lng": 78.9270},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Giddaluru", "stop_name": "Main Road", "lat": 15.3760, "lng": 78.9250},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Giddaluru", "stop_name": "Markapur Road", "lat": 15.3820, "lng": 78.9320},
    {"state": "Andhra Pradesh", "district": "Prakasam", "city": "Giddaluru", "stop_name": "Nandyal Road", "lat": 15.3720, "lng": 78.9200},

    # SPS Nellore
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Nellore", "stop_name": "APSRTC Bus Stand", "lat": 14.4426, "lng": 79.9865},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Nellore", "stop_name": "Potti Sreeramulu Bus Station", "lat": 14.4450, "lng": 79.9880},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Nellore", "stop_name": "Magunta Layout", "lat": 14.4350, "lng": 79.9750},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Nellore", "stop_name": "AC Subba Reddy Stadium Road", "lat": 14.4480, "lng": 79.9920},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Nellore", "stop_name": "Kavali Road", "lat": 14.4600, "lng": 79.9800},

    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Kavali", "stop_name": "APSRTC Bus Stand", "lat": 14.9130, "lng": 79.9930},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Kavali", "stop_name": "Railway Station Road", "lat": 14.9160, "lng": 79.9960},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Kavali", "stop_name": "Trunk Road", "lat": 14.9100, "lng": 79.9900},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Kavali", "stop_name": "NH16 Junction", "lat": 14.9200, "lng": 80.0050},

    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Gudur", "stop_name": "APSRTC Bus Stand", "lat": 14.1450, "lng": 79.8500},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Gudur", "stop_name": "Railway Station Road", "lat": 14.1480, "lng": 79.8540},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Gudur", "stop_name": "NH16 Junction", "lat": 14.1520, "lng": 79.8620},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Gudur", "stop_name": "Main Road", "lat": 14.1420, "lng": 79.8460},

    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Naidupeta", "stop_name": "APSRTC Bus Stand", "lat": 13.9080, "lng": 79.8960},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Naidupeta", "stop_name": "NH16 Junction", "lat": 13.9120, "lng": 79.9020},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Naidupeta", "stop_name": "Railway Station Road", "lat": 13.9050, "lng": 79.8920},
    {"state": "Andhra Pradesh", "district": "SPS Nellore", "city": "Naidupeta", "stop_name": "Main Road", "lat": 13.9070, "lng": 79.8940},

    # Tirupati
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Tirupati", "stop_name": "Srinivasa Bus Station", "lat": 13.6288, "lng": 79.4192},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Tirupati", "stop_name": "Balaji Bus Station", "lat": 13.6260, "lng": 79.4160},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Tirupati", "stop_name": "Alipiri", "lat": 13.6500, "lng": 79.4000},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Tirupati", "stop_name": "Tiruchanoor Road", "lat": 13.6180, "lng": 79.4350},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Tirupati", "stop_name": "Renigunta Road", "lat": 13.6350, "lng": 79.4450},

    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Piler", "stop_name": "APSRTC Bus Stand", "lat": 13.6490, "lng": 78.9420},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Piler", "stop_name": "Main Road", "lat": 13.6470, "lng": 78.9400},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Piler", "stop_name": "Madanapalle Road", "lat": 13.6520, "lng": 78.9350},
    {"state": "Andhra Pradesh", "district": "Tirupati", "city": "Piler", "stop_name": "Tirupati Road", "lat": 13.6440, "lng": 78.9480},

    # Chittoor
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Chittoor", "stop_name": "APSRTC Bus Stand", "lat": 13.2172, "lng": 79.1003},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Chittoor", "stop_name": "Gandhi Road", "lat": 13.2150, "lng": 79.0980},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Chittoor", "stop_name": "Palamaner Road", "lat": 13.2100, "lng": 79.0900},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Chittoor", "stop_name": "Puttur Road", "lat": 13.2220, "lng": 79.1100},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Chittoor", "stop_name": "Katpadi Road", "lat": 13.2050, "lng": 79.1050},

    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Madanapalle", "stop_name": "APSRTC Bus Stand", "lat": 13.5504, "lng": 78.5027},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Madanapalle", "stop_name": "Main Road", "lat": 13.5480, "lng": 78.5000},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Madanapalle", "stop_name": "Kadiri Road", "lat": 13.5550, "lng": 78.5080},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Madanapalle", "stop_name": "Punganur Road", "lat": 13.5420, "lng": 78.4950},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Madanapalle", "stop_name": "Chittoor Road", "lat": 13.5450, "lng": 78.5120},

    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Kuppam", "stop_name": "APSRTC Bus Stand", "lat": 12.7480, "lng": 78.3420},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Kuppam", "stop_name": "Railway Station Road", "lat": 12.7500, "lng": 78.3450},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Kuppam", "stop_name": "Main Road", "lat": 12.7460, "lng": 78.3400},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Kuppam", "stop_name": "Bangalore Road", "lat": 12.7420, "lng": 78.3350},

    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Palamaner", "stop_name": "APSRTC Bus Stand", "lat": 13.2010, "lng": 78.7520},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Palamaner", "stop_name": "NH69 Junction", "lat": 13.2050, "lng": 78.7580},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Palamaner", "stop_name": "Main Road", "lat": 13.1990, "lng": 78.7500},
    {"state": "Andhra Pradesh", "district": "Chittoor", "city": "Palamaner", "stop_name": "Chittoor Road", "lat": 13.1950, "lng": 78.7620},

    # Annamayya
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rayachoti", "stop_name": "APSRTC Bus Stand", "lat": 14.0583, "lng": 78.7525},
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rayachoti", "stop_name": "Main Road", "lat": 14.0560, "lng": 78.7500},
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rayachoti", "stop_name": "Kadapa Road", "lat": 14.0620, "lng": 78.7580},
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rayachoti", "stop_name": "Madanapalle Road", "lat": 14.0520, "lng": 78.7450},

    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rajampet", "stop_name": "APSRTC Bus Stand", "lat": 14.1860, "lng": 79.1550},
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rajampet", "stop_name": "Railway Station Road", "lat": 14.1880, "lng": 79.1580},
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rajampet", "stop_name": "Main Road", "lat": 14.1840, "lng": 79.1520},
    {"state": "Andhra Pradesh", "district": "Annamayya", "city": "Rajampet", "stop_name": "Kadapa Road", "lat": 14.1920, "lng": 79.1620},

    # YSR Kadapa
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Kadapa", "stop_name": "APSRTC Bus Stand", "lat": 14.4673, "lng": 78.8242},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Kadapa", "stop_name": "RTC Bus Station Road", "lat": 14.4690, "lng": 78.8260},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Kadapa", "stop_name": "Seven Roads Junction", "lat": 14.4640, "lng": 78.8200},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Kadapa", "stop_name": "Almaspet", "lat": 14.4720, "lng": 78.8300},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Kadapa", "stop_name": "Yerramukkapalli", "lat": 14.4580, "lng": 78.8150},

    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Proddatur", "stop_name": "APSRTC Bus Stand", "lat": 14.7504, "lng": 78.5507},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Proddatur", "stop_name": "Main Road", "lat": 14.7480, "lng": 78.5480},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Proddatur", "stop_name": "Jammalamadugu Road", "lat": 14.7550, "lng": 78.5420},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Proddatur", "stop_name": "Kadapa Road", "lat": 14.7420, "lng": 78.5580},

    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Badvel", "stop_name": "APSRTC Bus Stand", "lat": 14.7380, "lng": 79.0550},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Badvel", "stop_name": "Main Road", "lat": 14.7360, "lng": 79.0530},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Badvel", "stop_name": "Kadapa Road", "lat": 14.7300, "lng": 79.0480},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Badvel", "stop_name": "Porumamilla Road", "lat": 14.7450, "lng": 79.0620},

    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Jammalamadugu", "stop_name": "APSRTC Bus Stand", "lat": 14.8380, "lng": 78.3880},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Jammalamadugu", "stop_name": "Main Road", "lat": 14.8360, "lng": 78.3860},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Jammalamadugu", "stop_name": "Proddatur Road", "lat": 14.8320, "lng": 78.3920},
    {"state": "Andhra Pradesh", "district": "YSR Kadapa", "city": "Jammalamadugu", "stop_name": "Kadapa Road", "lat": 14.8420, "lng": 78.3800},

    # Sri Sathya Sai
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Puttaparthi", "stop_name": "APSRTC Bus Stand", "lat": 14.1670, "lng": 77.8110},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Puttaparthi", "stop_name": "Prasanthi Nilayam", "lat": 14.1650, "lng": 77.8130},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Puttaparthi", "stop_name": "Gopuram Road", "lat": 14.1680, "lng": 77.8100},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Puttaparthi", "stop_name": "Railway Station Road", "lat": 14.1750, "lng": 77.8000},

    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Hindupur", "stop_name": "APSRTC Bus Stand", "lat": 13.8294, "lng": 77.4912},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Hindupur", "stop_name": "Railway Station Road", "lat": 13.8320, "lng": 77.4950},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Hindupur", "stop_name": "Bangalore Road", "lat": 13.8250, "lng": 77.4880},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Hindupur", "stop_name": "Parigi Road", "lat": 13.8350, "lng": 77.4850},

    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Dharmavaram", "stop_name": "APSRTC Bus Stand", "lat": 14.4140, "lng": 77.7160},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Dharmavaram", "stop_name": "Railway Station Road", "lat": 14.4170, "lng": 77.7200},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Dharmavaram", "stop_name": "Main Road", "lat": 14.4120, "lng": 77.7120},
    {"state": "Andhra Pradesh", "district": "Sri Sathya Sai", "city": "Dharmavaram", "stop_name": "Kadiri Road", "lat": 14.4080, "lng": 77.7250},

    # Kurnool
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Kurnool", "stop_name": "APSRTC Bus Station", "lat": 15.8281, "lng": 78.0373},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Kurnool", "stop_name": "C-Camp", "lat": 15.8200, "lng": 78.0280},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Kurnool", "stop_name": "Bellary Chowrasta", "lat": 15.8320, "lng": 78.0420},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Kurnool", "stop_name": "Budhawarpet", "lat": 15.8250, "lng": 78.0330},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Kurnool", "stop_name": "Orvakal Road", "lat": 15.8100, "lng": 78.0600},

    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Adoni", "stop_name": "APSRTC Bus Stand", "lat": 15.6322, "lng": 77.2728},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Adoni", "stop_name": "Railway Station Road", "lat": 15.6350, "lng": 77.2760},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Adoni", "stop_name": "Bellary Road", "lat": 15.6280, "lng": 77.2680},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Adoni", "stop_name": "Mantralayam Road", "lat": 15.6380, "lng": 77.2800},

    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Dhone", "stop_name": "APSRTC Bus Stand", "lat": 15.3900, "lng": 77.8760},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Dhone", "stop_name": "Railway Station Road", "lat": 15.3920, "lng": 77.8800},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Dhone", "stop_name": "Main Road", "lat": 15.3880, "lng": 77.8720},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Dhone", "stop_name": "Kurnool Road", "lat": 15.3960, "lng": 77.8850},

    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Mantralayam", "stop_name": "APSRTC Bus Stand", "lat": 15.9400, "lng": 77.4200},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Mantralayam", "stop_name": "Main Road", "lat": 15.9380, "lng": 77.4180},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Mantralayam", "stop_name": "Railway Station Road", "lat": 15.9450, "lng": 77.4250},
    {"state": "Andhra Pradesh", "district": "Kurnool", "city": "Mantralayam", "stop_name": "Raichur Road", "lat": 15.9350, "lng": 77.4120},

    # Nandyal
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Nandyal", "stop_name": "APSRTC Bus Stand", "lat": 15.4786, "lng": 78.4836},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Nandyal", "stop_name": "Main Road", "lat": 15.4760, "lng": 78.4810},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Nandyal", "stop_name": "Atmakur Road", "lat": 15.4830, "lng": 78.4900},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Nandyal", "stop_name": "Kurnool Road", "lat": 15.4880, "lng": 78.4750},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Nandyal", "stop_name": "Allagadda Road", "lat": 15.4700, "lng": 78.4850},

    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Allagadda", "stop_name": "APSRTC Bus Stand", "lat": 15.1320, "lng": 78.5120},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Allagadda", "stop_name": "Main Road", "lat": 15.1300, "lng": 78.5100},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Allagadda", "stop_name": "Nandyal Road", "lat": 15.1380, "lng": 78.5180},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Allagadda", "stop_name": "Kadapa Road", "lat": 15.1250, "lng": 78.5050},

    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Banaganapalle", "stop_name": "APSRTC Bus Stand", "lat": 15.3180, "lng": 78.2250},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Banaganapalle", "stop_name": "Main Road", "lat": 15.3160, "lng": 78.2230},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Banaganapalle", "stop_name": "Nandyal Road", "lat": 15.3220, "lng": 78.2300},
    {"state": "Andhra Pradesh", "district": "Nandyal", "city": "Banaganapalle", "stop_name": "Koilakuntla Road", "lat": 15.3120, "lng": 78.2180},

    # --- TAMIL NADU ---
    # Chennai
    {"state": "Tamil Nadu", "district": "Chennai", "city": "Chennai", "stop_name": "CMBT Koyambedu", "lat": 13.0694, "lng": 80.1948},
    {"state": "Tamil Nadu", "district": "Chennai", "city": "Chennai", "stop_name": "Kilambakkam Kalaignar Centenary Bus Terminus", "lat": 12.8360, "lng": 80.0820},
    {"state": "Tamil Nadu", "district": "Chennai", "city": "Chennai", "stop_name": "Broadway", "lat": 13.0880, "lng": 80.2830},
    {"state": "Tamil Nadu", "district": "Chennai", "city": "Chennai", "stop_name": "Madhavaram", "lat": 13.1480, "lng": 80.2310},
    {"state": "Tamil Nadu", "district": "Chennai", "city": "Chennai", "stop_name": "Guindy", "lat": 13.0067, "lng": 80.2020},

    # Coimbatore
    {"state": "Tamil Nadu", "district": "Coimbatore", "city": "Coimbatore", "stop_name": "Gandhipuram Central Bus Stand", "lat": 11.0168, "lng": 76.9558},
    {"state": "Tamil Nadu", "district": "Coimbatore", "city": "Coimbatore", "stop_name": "Ukkadam Bus Stand", "lat": 10.9890, "lng": 76.9600},
    {"state": "Tamil Nadu", "district": "Coimbatore", "city": "Coimbatore", "stop_name": "Singanallur Bus Stand", "lat": 11.0020, "lng": 77.0250},
    {"state": "Tamil Nadu", "district": "Coimbatore", "city": "Coimbatore", "stop_name": "Gandhipuram Town Bus Stand", "lat": 11.0180, "lng": 76.9580},
    {"state": "Tamil Nadu", "district": "Coimbatore", "city": "Coimbatore", "stop_name": "Mettupalayam Road", "lat": 11.0350, "lng": 76.9450},

    # Madurai
    {"state": "Tamil Nadu", "district": "Madurai", "city": "Madurai", "stop_name": "Mattuthavani MGR Bus Stand", "lat": 9.9472, "lng": 78.1564},
    {"state": "Tamil Nadu", "district": "Madurai", "city": "Madurai", "stop_name": "Arappalayam Bus Stand", "lat": 9.9360, "lng": 78.1050},
    {"state": "Tamil Nadu", "district": "Madurai", "city": "Madurai", "stop_name": "Periyar Bus Stand", "lat": 9.9170, "lng": 78.1140},
    {"state": "Tamil Nadu", "district": "Madurai", "city": "Madurai", "stop_name": "Thirumangalam Road", "lat": 9.8800, "lng": 78.0500},
    {"state": "Tamil Nadu", "district": "Madurai", "city": "Madurai", "stop_name": "Kochadai", "lat": 9.9320, "lng": 78.0850},

    # Tiruchirappalli
    {"state": "Tamil Nadu", "district": "Tiruchirappalli", "city": "Tiruchirappalli", "stop_name": "Central Bus Stand", "lat": 10.7963, "lng": 78.6856},
    {"state": "Tamil Nadu", "district": "Tiruchirappalli", "city": "Tiruchirappalli", "stop_name": "Chatram Bus Stand", "lat": 10.8280, "lng": 78.6940},
    {"state": "Tamil Nadu", "district": "Tiruchirappalli", "city": "Tiruchirappalli", "stop_name": "Srirangam", "lat": 10.8620, "lng": 78.6920},
    {"state": "Tamil Nadu", "district": "Tiruchirappalli", "city": "Tiruchirappalli", "stop_name": "TVS Tollgate", "lat": 10.7850, "lng": 78.6980},
    {"state": "Tamil Nadu", "district": "Tiruchirappalli", "city": "Tiruchirappalli", "stop_name": "Thillai Nagar", "lat": 10.8190, "lng": 78.6820},

    # Salem
    {"state": "Tamil Nadu", "district": "Salem", "city": "Salem", "stop_name": "MGR Central Bus Stand", "lat": 11.6643, "lng": 78.1460},
    {"state": "Tamil Nadu", "district": "Salem", "city": "Salem", "stop_name": "Old Bus Stand", "lat": 11.6580, "lng": 78.1580},
    {"state": "Tamil Nadu", "district": "Salem", "city": "Salem", "stop_name": "New Bus Stand", "lat": 11.6650, "lng": 78.1440},
    {"state": "Tamil Nadu", "district": "Salem", "city": "Salem", "stop_name": "Five Roads", "lat": 11.6690, "lng": 78.1320},
    {"state": "Tamil Nadu", "district": "Salem", "city": "Salem", "stop_name": "Seelanaickenpatti", "lat": 11.6350, "lng": 78.1450},

    # Tiruppur
    {"state": "Tamil Nadu", "district": "Tiruppur", "city": "Tiruppur", "stop_name": "Central Bus Stand", "lat": 11.1085, "lng": 77.3411},
    {"state": "Tamil Nadu", "district": "Tiruppur", "city": "Tiruppur", "stop_name": "Old Bus Stand", "lat": 11.1050, "lng": 77.3450},
    {"state": "Tamil Nadu", "district": "Tiruppur", "city": "Tiruppur", "stop_name": "Avinashi Road", "lat": 11.1200, "lng": 77.3350},
    {"state": "Tamil Nadu", "district": "Tiruppur", "city": "Tiruppur", "stop_name": "Kangeyam Road", "lat": 11.1000, "lng": 77.3550},
    {"state": "Tamil Nadu", "district": "Tiruppur", "city": "Tiruppur", "stop_name": "Palladam Road", "lat": 11.0920, "lng": 77.3300},

    # Erode
    {"state": "Tamil Nadu", "district": "Erode", "city": "Erode", "stop_name": "Central Bus Stand", "lat": 11.3410, "lng": 77.7172},
    {"state": "Tamil Nadu", "district": "Erode", "city": "Erode", "stop_name": "Swastik Circle", "lat": 11.3430, "lng": 77.7200},
    {"state": "Tamil Nadu", "district": "Erode", "city": "Erode", "stop_name": "Perundurai Road", "lat": 11.3350, "lng": 77.7050},
    {"state": "Tamil Nadu", "district": "Erode", "city": "Erode", "stop_name": "Solar", "lat": 11.3180, "lng": 77.7450},
    {"state": "Tamil Nadu", "district": "Erode", "city": "Erode", "stop_name": "Bhavani Road", "lat": 11.3600, "lng": 77.7250},

    # Thanjavur
    {"state": "Tamil Nadu", "district": "Thanjavur", "city": "Thanjavur", "stop_name": "New Bus Stand", "lat": 10.7680, "lng": 79.1120},
    {"state": "Tamil Nadu", "district": "Thanjavur", "city": "Thanjavur", "stop_name": "Old Bus Stand", "lat": 10.7850, "lng": 79.1380},
    {"state": "Tamil Nadu", "district": "Thanjavur", "city": "Thanjavur", "stop_name": "Medical College Road", "lat": 10.7600, "lng": 79.1050},
    {"state": "Tamil Nadu", "district": "Thanjavur", "city": "Thanjavur", "stop_name": "Vallam Road", "lat": 10.7450, "lng": 79.0600},
    {"state": "Tamil Nadu", "district": "Thanjavur", "city": "Thanjavur", "stop_name": "Railway Station", "lat": 10.7800, "lng": 79.1320},

    # Vellore
    {"state": "Tamil Nadu", "district": "Vellore", "city": "Vellore", "stop_name": "New Bus Stand", "lat": 12.9250, "lng": 79.1350},
    {"state": "Tamil Nadu", "district": "Vellore", "city": "Vellore", "stop_name": "Old Bus Stand", "lat": 12.9180, "lng": 79.1320},
    {"state": "Tamil Nadu", "district": "Vellore", "city": "Vellore", "stop_name": "Katpadi", "lat": 12.9780, "lng": 79.1380},
    {"state": "Tamil Nadu", "district": "Vellore", "city": "Vellore", "stop_name": "CMC Junction", "lat": 12.9220, "lng": 79.1340},
    {"state": "Tamil Nadu", "district": "Vellore", "city": "Vellore", "stop_name": "Sathuvachari", "lat": 12.9350, "lng": 79.1620},

    # Tirunelveli
    {"state": "Tamil Nadu", "district": "Tirunelveli", "city": "Tirunelveli", "stop_name": "New Bus Stand", "lat": 8.7050, "lng": 77.7280},
    {"state": "Tamil Nadu", "district": "Tirunelveli", "city": "Tirunelveli", "stop_name": "Palayamkottai", "lat": 8.7180, "lng": 77.7450},
    {"state": "Tamil Nadu", "district": "Tirunelveli", "city": "Tirunelveli", "stop_name": "Vannarpettai", "lat": 8.7250, "lng": 77.7180},
    {"state": "Tamil Nadu", "district": "Tirunelveli", "city": "Tirunelveli", "stop_name": "Junction", "lat": 8.7300, "lng": 77.7050},
    {"state": "Tamil Nadu", "district": "Tirunelveli", "city": "Tirunelveli", "stop_name": "Melapalayam", "lat": 8.6950, "lng": 77.7120},

    # Thoothukudi
    {"state": "Tamil Nadu", "district": "Thoothukudi", "city": "Thoothukudi", "stop_name": "New Bus Stand", "lat": 8.8050, "lng": 78.1380},
    {"state": "Tamil Nadu", "district": "Thoothukudi", "city": "Thoothukudi", "stop_name": "Old Bus Stand", "lat": 8.8020, "lng": 78.1500},
    {"state": "Tamil Nadu", "district": "Thoothukudi", "city": "Thoothukudi", "stop_name": "Railway Station Road", "lat": 8.7980, "lng": 78.1540},
    {"state": "Tamil Nadu", "district": "Thoothukudi", "city": "Thoothukudi", "stop_name": "Millerpuram", "lat": 8.8000, "lng": 78.1250},
    {"state": "Tamil Nadu", "district": "Thoothukudi", "city": "Thoothukudi", "stop_name": "Palayamkottai Road", "lat": 8.8080, "lng": 78.1300},

    # Dindigul
    {"state": "Tamil Nadu", "district": "Dindigul", "city": "Dindigul", "stop_name": "Bus Stand", "lat": 10.3624, "lng": 77.9695},
    {"state": "Tamil Nadu", "district": "Dindigul", "city": "Dindigul", "stop_name": "Railway Station Road", "lat": 10.3650, "lng": 77.9730},
    {"state": "Tamil Nadu", "district": "Dindigul", "city": "Dindigul", "stop_name": "Palani Road", "lat": 10.3680, "lng": 77.9620},
    {"state": "Tamil Nadu", "district": "Dindigul", "city": "Dindigul", "stop_name": "Batlagundu Road", "lat": 10.3550, "lng": 77.9580},
    {"state": "Tamil Nadu", "district": "Dindigul", "city": "Dindigul", "stop_name": "Trichy Road", "lat": 10.3700, "lng": 77.9780},

    # Karur
    {"state": "Tamil Nadu", "district": "Karur", "city": "Karur", "stop_name": "Bus Stand", "lat": 10.9601, "lng": 78.0766},
    {"state": "Tamil Nadu", "district": "Karur", "city": "Karur", "stop_name": "Railway Station Road", "lat": 10.9620, "lng": 78.0800},
    {"state": "Tamil Nadu", "district": "Karur", "city": "Karur", "stop_name": "Five Roads", "lat": 10.9650, "lng": 78.0720},
    {"state": "Tamil Nadu", "district": "Karur", "city": "Karur", "stop_name": "Covai Road", "lat": 10.9580, "lng": 78.0650},
    {"state": "Tamil Nadu", "district": "Karur", "city": "Karur", "stop_name": "Trichy Road", "lat": 10.9630, "lng": 78.0880},

    # Namakkal
    {"state": "Tamil Nadu", "district": "Namakkal", "city": "Namakkal", "stop_name": "Bus Stand", "lat": 11.2189, "lng": 78.1674},
    {"state": "Tamil Nadu", "district": "Namakkal", "city": "Namakkal", "stop_name": "Mohanur Road", "lat": 11.2150, "lng": 78.1650},
    {"state": "Tamil Nadu", "district": "Namakkal", "city": "Namakkal", "stop_name": "Salem Road", "lat": 11.2250, "lng": 78.1700},
    {"state": "Tamil Nadu", "district": "Namakkal", "city": "Namakkal", "stop_name": "Trichy Road", "lat": 11.2120, "lng": 78.1720},
    {"state": "Tamil Nadu", "district": "Namakkal", "city": "Namakkal", "stop_name": "Paramathi Road", "lat": 11.2080, "lng": 78.1600},

    # Dharmapuri
    {"state": "Tamil Nadu", "district": "Dharmapuri", "city": "Dharmapuri", "stop_name": "Bus Stand", "lat": 12.1357, "lng": 78.1582},
    {"state": "Tamil Nadu", "district": "Dharmapuri", "city": "Dharmapuri", "stop_name": "Railway Station Road", "lat": 12.1380, "lng": 78.1620},
    {"state": "Tamil Nadu", "district": "Dharmapuri", "city": "Dharmapuri", "stop_name": "Salem Road", "lat": 12.1300, "lng": 78.1550},
    {"state": "Tamil Nadu", "district": "Dharmapuri", "city": "Dharmapuri", "stop_name": "Pennagaram Road", "lat": 12.1400, "lng": 78.1500},
    {"state": "Tamil Nadu", "district": "Dharmapuri", "city": "Dharmapuri", "stop_name": "Bharathipuram", "lat": 12.1450, "lng": 78.1650},

    # Krishnagiri
    {"state": "Tamil Nadu", "district": "Krishnagiri", "city": "Krishnagiri", "stop_name": "Bus Stand", "lat": 12.5266, "lng": 78.2144},
    {"state": "Tamil Nadu", "district": "Krishnagiri", "city": "Krishnagiri", "stop_name": "Bangalore Road", "lat": 12.5320, "lng": 78.2100},
    {"state": "Tamil Nadu", "district": "Krishnagiri", "city": "Krishnagiri", "stop_name": "Salem Road", "lat": 12.5200, "lng": 78.2180},
    {"state": "Tamil Nadu", "district": "Krishnagiri", "city": "Krishnagiri", "stop_name": "Hosur Road", "lat": 12.5380, "lng": 78.2050},
    {"state": "Tamil Nadu", "district": "Krishnagiri", "city": "Krishnagiri", "stop_name": "Oldpet", "lat": 12.5240, "lng": 78.2120},

    # Chengalpattu
    {"state": "Tamil Nadu", "district": "Chengalpattu", "city": "Chengalpattu", "stop_name": "Bus Stand", "lat": 12.6841, "lng": 79.9836},
    {"state": "Tamil Nadu", "district": "Chengalpattu", "city": "Chengalpattu", "stop_name": "Railway Station Road", "lat": 12.6860, "lng": 79.9860},
    {"state": "Tamil Nadu", "district": "Chengalpattu", "city": "Chengalpattu", "stop_name": "GST Road", "lat": 12.6880, "lng": 79.9800},
    {"state": "Tamil Nadu", "district": "Chengalpattu", "city": "Chengalpattu", "stop_name": "Old Bus Stand", "lat": 12.6820, "lng": 79.9820},
    {"state": "Tamil Nadu", "district": "Chengalpattu", "city": "Chengalpattu", "stop_name": "Paranur", "lat": 12.7150, "lng": 79.9920},

    # Kancheepuram
    {"state": "Tamil Nadu", "district": "Kancheepuram", "city": "Kancheepuram", "stop_name": "Bus Stand", "lat": 12.8342, "lng": 79.7036},
    {"state": "Tamil Nadu", "district": "Kancheepuram", "city": "Kancheepuram", "stop_name": "Gandhi Road", "lat": 12.8360, "lng": 79.7060},
    {"state": "Tamil Nadu", "district": "Kancheepuram", "city": "Kancheepuram", "stop_name": "Railway Station Road", "lat": 12.8400, "lng": 79.7100},
    {"state": "Tamil Nadu", "district": "Kancheepuram", "city": "Kancheepuram", "stop_name": "Ennaikaran", "lat": 12.8450, "lng": 79.6980},
    {"state": "Tamil Nadu", "district": "Kancheepuram", "city": "Kancheepuram", "stop_name": "Orikkai", "lat": 12.8220, "lng": 79.6950},

    # Villupuram
    {"state": "Tamil Nadu", "district": "Villupuram", "city": "Villupuram", "stop_name": "Bus Stand", "lat": 11.9401, "lng": 79.4861},
    {"state": "Tamil Nadu", "district": "Villupuram", "city": "Villupuram", "stop_name": "Railway Station Road", "lat": 11.9430, "lng": 79.4900},
    {"state": "Tamil Nadu", "district": "Villupuram", "city": "Villupuram", "stop_name": "Gingee Road", "lat": 11.9480, "lng": 79.4820},
    {"state": "Tamil Nadu", "district": "Villupuram", "city": "Villupuram", "stop_name": "Pondy Road", "lat": 11.9380, "lng": 79.4950},
    {"state": "Tamil Nadu", "district": "Villupuram", "city": "Villupuram", "stop_name": "Trichy Road", "lat": 11.9320, "lng": 79.4800},

    # Cuddalore
    {"state": "Tamil Nadu", "district": "Cuddalore", "city": "Cuddalore", "stop_name": "Bus Stand", "lat": 11.7480, "lng": 79.7714},
    {"state": "Tamil Nadu", "district": "Cuddalore", "city": "Cuddalore", "stop_name": "Old Town", "lat": 11.7420, "lng": 79.7780},
    {"state": "Tamil Nadu", "district": "Cuddalore", "city": "Cuddalore", "stop_name": "New Town", "lat": 11.7520, "lng": 79.7650},
    {"state": "Tamil Nadu", "district": "Cuddalore", "city": "Cuddalore", "stop_name": "Singarathope", "lat": 11.7380, "lng": 79.7750},
    {"state": "Tamil Nadu", "district": "Cuddalore", "city": "Cuddalore", "stop_name": "Puducherry Road", "lat": 11.7600, "lng": 79.7680},

    # Nagapattinam
    {"state": "Tamil Nadu", "district": "Nagapattinam", "city": "Nagapattinam", "stop_name": "Bus Stand", "lat": 10.7672, "lng": 79.8449},
    {"state": "Tamil Nadu", "district": "Nagapattinam", "city": "Nagapattinam", "stop_name": "Railway Station Road", "lat": 10.7700, "lng": 79.8480},
    {"state": "Tamil Nadu", "district": "Nagapattinam", "city": "Nagapattinam", "stop_name": "New Bus Stand Road", "lat": 10.7650, "lng": 79.8420},
    {"state": "Tamil Nadu", "district": "Nagapattinam", "city": "Nagapattinam", "stop_name": "Velankanni Road", "lat": 10.7500, "lng": 79.8400},
    {"state": "Tamil Nadu", "district": "Nagapattinam", "city": "Nagapattinam", "stop_name": "Thiruvallur Road", "lat": 10.7720, "lng": 79.8380},

    # Mayiladuthurai
    {"state": "Tamil Nadu", "district": "Mayiladuthurai", "city": "Mayiladuthurai", "stop_name": "Bus Stand", "lat": 11.1085, "lng": 79.6568},
    {"state": "Tamil Nadu", "district": "Mayiladuthurai", "city": "Mayiladuthurai", "stop_name": "Railway Station Road", "lat": 11.1120, "lng": 79.6600},
    {"state": "Tamil Nadu", "district": "Mayiladuthurai", "city": "Mayiladuthurai", "stop_name": "Kumbakonam Road", "lat": 11.1050, "lng": 79.6500},
    {"state": "Tamil Nadu", "district": "Mayiladuthurai", "city": "Mayiladuthurai", "stop_name": "Sirkazhi Road", "lat": 11.1150, "lng": 79.6620},
    {"state": "Tamil Nadu", "district": "Mayiladuthurai", "city": "Mayiladuthurai", "stop_name": "Poompuhar Road", "lat": 11.1020, "lng": 79.6650},

    # Pudukkottai
    {"state": "Tamil Nadu", "district": "Pudukkottai", "city": "Pudukkottai", "stop_name": "Bus Stand", "lat": 10.3833, "lng": 78.8001},
    {"state": "Tamil Nadu", "district": "Pudukkottai", "city": "Pudukkottai", "stop_name": "Railway Station Road", "lat": 10.3860, "lng": 78.8040},
    {"state": "Tamil Nadu", "district": "Pudukkottai", "city": "Pudukkottai", "stop_name": "Trichy Road", "lat": 10.3900, "lng": 78.7950},
    {"state": "Tamil Nadu", "district": "Pudukkottai", "city": "Pudukkottai", "stop_name": "Thanjavur Road", "lat": 10.3950, "lng": 78.8100},
    {"state": "Tamil Nadu", "district": "Pudukkottai", "city": "Pudukkottai", "stop_name": "Madurai Road", "lat": 10.3780, "lng": 78.7920},

    # Sivaganga
    {"state": "Tamil Nadu", "district": "Sivaganga", "city": "Sivaganga", "stop_name": "Bus Stand", "lat": 9.8450, "lng": 78.4800},
    {"state": "Tamil Nadu", "district": "Sivaganga", "city": "Sivaganga", "stop_name": "Railway Station Road", "lat": 9.8480, "lng": 78.4840},
    {"state": "Tamil Nadu", "district": "Sivaganga", "city": "Sivaganga", "stop_name": "Madurai Road", "lat": 9.8420, "lng": 78.4750},
    {"state": "Tamil Nadu", "district": "Sivaganga", "city": "Sivaganga", "stop_name": "Manamadurai Road", "lat": 9.8380, "lng": 78.4850},
    {"state": "Tamil Nadu", "district": "Sivaganga", "city": "Sivaganga", "stop_name": "Karaikudi Road", "lat": 9.8520, "lng": 78.4900},

    # Ramanathapuram
    {"state": "Tamil Nadu", "district": "Ramanathapuram", "city": "Ramanathapuram", "stop_name": "Bus Stand", "lat": 9.3710, "lng": 78.8300},
    {"state": "Tamil Nadu", "district": "Ramanathapuram", "city": "Ramanathapuram", "stop_name": "Railway Station Road", "lat": 9.3740, "lng": 78.8340},
    {"state": "Tamil Nadu", "district": "Ramanathapuram", "city": "Ramanathapuram", "stop_name": "Madurai Road", "lat": 9.3750, "lng": 78.8220},
    {"state": "Tamil Nadu", "district": "Ramanathapuram", "city": "Ramanathapuram", "stop_name": "Rameswaram Road", "lat": 9.3650, "lng": 78.8400},
    {"state": "Tamil Nadu", "district": "Ramanathapuram", "city": "Ramanathapuram", "stop_name": "Paramakudi Road", "lat": 9.3800, "lng": 78.8150},

    # Virudhunagar
    {"state": "Tamil Nadu", "district": "Virudhunagar", "city": "Virudhunagar", "stop_name": "Bus Stand", "lat": 9.5870, "lng": 77.9600},
    {"state": "Tamil Nadu", "district": "Virudhunagar", "city": "Virudhunagar", "stop_name": "Railway Station Road", "lat": 9.5900, "lng": 77.9640},
    {"state": "Tamil Nadu", "district": "Virudhunagar", "city": "Virudhunagar", "stop_name": "Madurai Road", "lat": 9.5950, "lng": 77.9550},
    {"state": "Tamil Nadu", "district": "Virudhunagar", "city": "Virudhunagar", "stop_name": "Sivakasi Road", "lat": 9.5820, "lng": 77.9500},
    {"state": "Tamil Nadu", "district": "Virudhunagar", "city": "Virudhunagar", "stop_name": "Aruppukkottai Road", "lat": 9.5840, "lng": 77.9680},

    # Tenkasi
    {"state": "Tamil Nadu", "district": "Tenkasi", "city": "Tenkasi", "stop_name": "Bus Stand", "lat": 8.9593, "lng": 77.3150},
    {"state": "Tamil Nadu", "district": "Tenkasi", "city": "Tenkasi", "stop_name": "Railway Station Road", "lat": 8.9620, "lng": 77.3180},
    {"state": "Tamil Nadu", "district": "Tenkasi", "city": "Tenkasi", "stop_name": "Courtallam Road", "lat": 8.9520, "lng": 77.3050},
    {"state": "Tamil Nadu", "district": "Tenkasi", "city": "Tenkasi", "stop_name": "Rajapalayam Road", "lat": 8.9680, "lng": 77.3200},
    {"state": "Tamil Nadu", "district": "Tenkasi", "city": "Tenkasi", "stop_name": "Alangulam Road", "lat": 8.9550, "lng": 77.3250},

    # Kanniyakumari
    {"state": "Tamil Nadu", "district": "Kanniyakumari", "city": "Nagercoil", "stop_name": "Vadasery Bus Stand", "lat": 8.1880, "lng": 77.4320},
    {"state": "Tamil Nadu", "district": "Kanniyakumari", "city": "Nagercoil", "stop_name": "Anna Bus Stand", "lat": 8.1820, "lng": 77.4350},
    {"state": "Tamil Nadu", "district": "Kanniyakumari", "city": "Nagercoil", "stop_name": "Kottar", "lat": 8.1750, "lng": 77.4420},
    {"state": "Tamil Nadu", "district": "Kanniyakumari", "city": "Nagercoil", "stop_name": "Parvathipuram", "lat": 8.1950, "lng": 77.4200},
    {"state": "Tamil Nadu", "district": "Kanniyakumari", "city": "Nagercoil", "stop_name": "Marthandam Road", "lat": 8.2050, "lng": 77.4100},

    # The Nilgiris
    {"state": "Tamil Nadu", "district": "The Nilgiris", "city": "Ooty", "stop_name": "Udhagamandalam Bus Stand", "lat": 11.4064, "lng": 76.6932},
    {"state": "Tamil Nadu", "district": "The Nilgiris", "city": "Ooty", "stop_name": "Charing Cross", "lat": 11.4120, "lng": 76.7020},
    {"state": "Tamil Nadu", "district": "The Nilgiris", "city": "Ooty", "stop_name": "Railway Station", "lat": 11.4040, "lng": 76.6950},
    {"state": "Tamil Nadu", "district": "The Nilgiris", "city": "Ooty", "stop_name": "Lovedale Junction", "lat": 11.3850, "lng": 76.7080},
    {"state": "Tamil Nadu", "district": "The Nilgiris", "city": "Ooty", "stop_name": "Coonoor Road", "lat": 11.3980, "lng": 76.7150},

    # Theni
    {"state": "Tamil Nadu", "district": "Theni", "city": "Theni", "stop_name": "Bus Stand", "lat": 10.0104, "lng": 77.4768},
    {"state": "Tamil Nadu", "district": "Theni", "city": "Theni", "stop_name": "Periyakulam Road", "lat": 10.0180, "lng": 77.4820},
    {"state": "Tamil Nadu", "district": "Theni", "city": "Theni", "stop_name": "Cumbum Road", "lat": 10.0050, "lng": 77.4700},
    {"state": "Tamil Nadu", "district": "Theni", "city": "Theni", "stop_name": "Madurai Road", "lat": 10.0120, "lng": 77.4850},
    {"state": "Tamil Nadu", "district": "Theni", "city": "Theni", "stop_name": "Bodinayakanur Road", "lat": 10.0080, "lng": 77.4650},

    # Perambalur
    {"state": "Tamil Nadu", "district": "Perambalur", "city": "Perambalur", "stop_name": "Bus Stand", "lat": 11.2340, "lng": 78.8820},
    {"state": "Tamil Nadu", "district": "Perambalur", "city": "Perambalur", "stop_name": "Trichy Road", "lat": 11.2300, "lng": 78.8800},
    {"state": "Tamil Nadu", "district": "Perambalur", "city": "Perambalur", "stop_name": "Attur Road", "lat": 11.2400, "lng": 78.8750},
    {"state": "Tamil Nadu", "district": "Perambalur", "city": "Perambalur", "stop_name": "Ariyalur Road", "lat": 11.2320, "lng": 78.8900},
    {"state": "Tamil Nadu", "district": "Perambalur", "city": "Perambalur", "stop_name": "Old Bus Stand", "lat": 11.2360, "lng": 78.8840},

    # Ariyalur
    {"state": "Tamil Nadu", "district": "Ariyalur", "city": "Ariyalur", "stop_name": "Bus Stand", "lat": 11.1400, "lng": 79.0750},
    {"state": "Tamil Nadu", "district": "Ariyalur", "city": "Ariyalur", "stop_name": "Trichy Road", "lat": 11.1380, "lng": 79.0720},
    {"state": "Tamil Nadu", "district": "Ariyalur", "city": "Ariyalur", "stop_name": "Jayankondam Road", "lat": 11.1450, "lng": 79.0820},
    {"state": "Tamil Nadu", "district": "Ariyalur", "city": "Ariyalur", "stop_name": "Perambalur Road", "lat": 11.1420, "lng": 79.0680},
    {"state": "Tamil Nadu", "district": "Ariyalur", "city": "Ariyalur", "stop_name": "Railway Station Road", "lat": 11.1350, "lng": 79.0780},

    # Kallakurichi
    {"state": "Tamil Nadu", "district": "Kallakurichi", "city": "Kallakurichi", "stop_name": "Bus Stand", "lat": 11.7380, "lng": 78.9630},
    {"state": "Tamil Nadu", "district": "Kallakurichi", "city": "Kallakurichi", "stop_name": "Salem Road", "lat": 11.7350, "lng": 78.9580},
    {"state": "Tamil Nadu", "district": "Kallakurichi", "city": "Kallakurichi", "stop_name": "Ulundurpet Road", "lat": 11.7420, "lng": 78.9700},
    {"state": "Tamil Nadu", "district": "Kallakurichi", "city": "Kallakurichi", "stop_name": "Sankarapuram Road", "lat": 11.7450, "lng": 78.9650},
    {"state": "Tamil Nadu", "district": "Kallakurichi", "city": "Kallakurichi", "stop_name": "Chinnasalem Road", "lat": 11.7300, "lng": 78.9520},

    # Tiruvannamalai
    {"state": "Tamil Nadu", "district": "Tiruvannamalai", "city": "Tiruvannamalai", "stop_name": "Bus Stand", "lat": 12.2253, "lng": 79.0747},
    {"state": "Tamil Nadu", "district": "Tiruvannamalai", "city": "Tiruvannamalai", "stop_name": "Railway Station Road", "lat": 12.2280, "lng": 79.0780},
    {"state": "Tamil Nadu", "district": "Tiruvannamalai", "city": "Tiruvannamalai", "stop_name": "Gingee Road", "lat": 12.2320, "lng": 79.0820},
    {"state": "Tamil Nadu", "district": "Tiruvannamalai", "city": "Tiruvannamalai", "stop_name": "Chengam Road", "lat": 12.2200, "lng": 79.0650},
    {"state": "Tamil Nadu", "district": "Tiruvannamalai", "city": "Tiruvannamalai", "stop_name": "Polur Road", "lat": 12.2380, "lng": 79.0720},

    # Tirupattur
    {"state": "Tamil Nadu", "district": "Tirupattur", "city": "Tirupattur", "stop_name": "Bus Stand", "lat": 12.4920, "lng": 78.5670},
    {"state": "Tamil Nadu", "district": "Tirupattur", "city": "Tirupattur", "stop_name": "Railway Station Road", "lat": 12.4950, "lng": 78.5700},
    {"state": "Tamil Nadu", "district": "Tirupattur", "city": "Tirupattur", "stop_name": "Vaniyambadi Road", "lat": 12.5020, "lng": 78.5750},
    {"state": "Tamil Nadu", "district": "Tirupattur", "city": "Tirupattur", "stop_name": "Krishnagiri Road", "lat": 12.4880, "lng": 78.5600},
    {"state": "Tamil Nadu", "district": "Tirupattur", "city": "Tirupattur", "stop_name": "Ambur Road", "lat": 12.4980, "lng": 78.5820},

    # Ranipet
    {"state": "Tamil Nadu", "district": "Ranipet", "city": "Ranipet", "stop_name": "Bus Stand", "lat": 12.9280, "lng": 79.3330},
    {"state": "Tamil Nadu", "district": "Ranipet", "city": "Ranipet", "stop_name": "Arcot", "lat": 12.9050, "lng": 79.3300},
    {"state": "Tamil Nadu", "district": "Ranipet", "city": "Ranipet", "stop_name": "Walajah", "lat": 12.9350, "lng": 79.3620},
    {"state": "Tamil Nadu", "district": "Ranipet", "city": "Ranipet", "stop_name": "Railway Station Road", "lat": 12.9400, "lng": 79.3400},
    {"state": "Tamil Nadu", "district": "Ranipet", "city": "Ranipet", "stop_name": "Chennai-Bangalore Road", "lat": 12.9220, "lng": 79.3250},

    # --- TELANGANA ---
    # Hyderabad
    {"state": "Telangana", "district": "Hyderabad", "city": "Hyderabad", "stop_name": "MGBS", "lat": 17.3787, "lng": 78.4805},
    {"state": "Telangana", "district": "Hyderabad", "city": "Hyderabad", "stop_name": "JBS Secunderabad", "lat": 17.4486, "lng": 78.4984},
    {"state": "Telangana", "district": "Hyderabad", "city": "Hyderabad", "stop_name": "LB Nagar", "lat": 17.3457, "lng": 78.5522},
    {"state": "Telangana", "district": "Hyderabad", "city": "Hyderabad", "stop_name": "Kukatpally", "lat": 17.4849, "lng": 78.4138},
    {"state": "Telangana", "district": "Hyderabad", "city": "Hyderabad", "stop_name": "Aramghar", "lat": 17.3200, "lng": 78.4350},

    # Medchal-Malkajgiri
    {"state": "Telangana", "district": "Medchal-Malkajgiri", "city": "Uppal", "stop_name": "Uppal Bus Stop", "lat": 17.4018, "lng": 78.5602},
    {"state": "Telangana", "district": "Medchal-Malkajgiri", "city": "Uppal", "stop_name": "Moula Ali", "lat": 17.4520, "lng": 78.5680},
    {"state": "Telangana", "district": "Medchal-Malkajgiri", "city": "Uppal", "stop_name": "ECIL X Roads", "lat": 17.4720, "lng": 78.5680},
    {"state": "Telangana", "district": "Medchal-Malkajgiri", "city": "Uppal", "stop_name": "Keesara", "lat": 17.5180, "lng": 78.6850},
    {"state": "Telangana", "district": "Medchal-Malkajgiri", "city": "Uppal", "stop_name": "Nacharam", "lat": 17.4320, "lng": 78.5580},

    # Rangareddy
    {"state": "Telangana", "district": "Rangareddy", "city": "Shamshabad", "stop_name": "Shamshabad Bus Stop", "lat": 17.2520, "lng": 78.3980},
    {"state": "Telangana", "district": "Rangareddy", "city": "Shamshabad", "stop_name": "RGIA Airport", "lat": 17.2403, "lng": 78.4294},
    {"state": "Telangana", "district": "Rangareddy", "city": "Shamshabad", "stop_name": "Aramghar", "lat": 17.3200, "lng": 78.4350},
    {"state": "Telangana", "district": "Rangareddy", "city": "Shamshabad", "stop_name": "Rajendranagar", "lat": 17.3180, "lng": 78.4050},
    {"state": "Telangana", "district": "Rangareddy", "city": "Shamshabad", "stop_name": "Shamshabad ORR Junction", "lat": 17.2600, "lng": 78.3880},

    # Sangareddy
    {"state": "Telangana", "district": "Sangareddy", "city": "Sangareddy", "stop_name": "Bus Station", "lat": 17.6294, "lng": 78.0864},
    {"state": "Telangana", "district": "Sangareddy", "city": "Sangareddy", "stop_name": "Patancheru", "lat": 17.5280, "lng": 78.2680},
    {"state": "Telangana", "district": "Sangareddy", "city": "Sangareddy", "stop_name": "Zaheerabad Road Junction", "lat": 17.6220, "lng": 78.0750},
    {"state": "Telangana", "district": "Sangareddy", "city": "Sangareddy", "stop_name": "Sadashivpet", "lat": 17.6180, "lng": 77.9500},
    {"state": "Telangana", "district": "Sangareddy", "city": "Sangareddy", "stop_name": "Kandi", "lat": 17.5850, "lng": 78.1120},

    # Medak
    {"state": "Telangana", "district": "Medak", "city": "Medak", "stop_name": "Bus Station", "lat": 18.0460, "lng": 78.2630},
    {"state": "Telangana", "district": "Medak", "city": "Medak", "stop_name": "Narsapur Road", "lat": 18.0400, "lng": 78.2600},
    {"state": "Telangana", "district": "Medak", "city": "Medak", "stop_name": "Toopran Road", "lat": 18.0500, "lng": 78.2750},
    {"state": "Telangana", "district": "Medak", "city": "Medak", "stop_name": "Ramayampet Road", "lat": 18.0550, "lng": 78.2700},

    # Nizamabad
    {"state": "Telangana", "district": "Nizamabad", "city": "Nizamabad", "stop_name": "Bus Station", "lat": 18.6725, "lng": 78.0941},
    {"state": "Telangana", "district": "Nizamabad", "city": "Nizamabad", "stop_name": "Armoor Road", "lat": 18.6800, "lng": 78.1050},
    {"state": "Telangana", "district": "Nizamabad", "city": "Nizamabad", "stop_name": "Bodhan Road", "lat": 18.6650, "lng": 78.0800},
    {"state": "Telangana", "district": "Nizamabad", "city": "Nizamabad", "stop_name": "Railway Station Road", "lat": 18.6750, "lng": 78.0980},
    {"state": "Telangana", "district": "Nizamabad", "city": "Nizamabad", "stop_name": "Hyderabad Road", "lat": 18.6600, "lng": 78.0900},

    # Kamareddy
    {"state": "Telangana", "district": "Kamareddy", "city": "Kamareddy", "stop_name": "Bus Station", "lat": 18.3220, "lng": 78.3370},
    {"state": "Telangana", "district": "Kamareddy", "city": "Kamareddy", "stop_name": "Banswada Road", "lat": 18.3250, "lng": 78.3320},
    {"state": "Telangana", "district": "Kamareddy", "city": "Kamareddy", "stop_name": "Yellareddy Road", "lat": 18.3180, "lng": 78.3300},
    {"state": "Telangana", "district": "Kamareddy", "city": "Kamareddy", "stop_name": "Nizamabad Road", "lat": 18.3280, "lng": 78.3420},

    # Adilabad
    {"state": "Telangana", "district": "Adilabad", "city": "Adilabad", "stop_name": "Bus Station", "lat": 19.6641, "lng": 78.5320},
    {"state": "Telangana", "district": "Adilabad", "city": "Adilabad", "stop_name": "Utnoor Road", "lat": 19.6600, "lng": 78.5380},
    {"state": "Telangana", "district": "Adilabad", "city": "Adilabad", "stop_name": "Boath Road", "lat": 19.6550, "lng": 78.5250},
    {"state": "Telangana", "district": "Adilabad", "city": "Adilabad", "stop_name": "Mavala", "lat": 19.6450, "lng": 78.5300},
    {"state": "Telangana", "district": "Adilabad", "city": "Adilabad", "stop_name": "Bela Road", "lat": 19.6700, "lng": 78.5400},

    # Komaram Bheem Asifabad
    {"state": "Telangana", "district": "Komaram Bheem Asifabad", "city": "Asifabad", "stop_name": "Bus Station", "lat": 19.3600, "lng": 79.2800},
    {"state": "Telangana", "district": "Komaram Bheem Asifabad", "city": "Asifabad", "stop_name": "Kagaznagar Road", "lat": 19.3650, "lng": 79.2880},
    {"state": "Telangana", "district": "Komaram Bheem Asifabad", "city": "Asifabad", "stop_name": "Sirpur Road", "lat": 19.3700, "lng": 79.2950},
    {"state": "Telangana", "district": "Komaram Bheem Asifabad", "city": "Asifabad", "stop_name": "Rebbena", "lat": 19.3450, "lng": 79.2650},

    # Mancherial
    {"state": "Telangana", "district": "Mancherial", "city": "Mancherial", "stop_name": "Bus Station", "lat": 18.8710, "lng": 79.4620},
    {"state": "Telangana", "district": "Mancherial", "city": "Mancherial", "stop_name": "Bellampalli Road", "lat": 18.8750, "lng": 79.4680},
    {"state": "Telangana", "district": "Mancherial", "city": "Mancherial", "stop_name": "Luxettipet Road", "lat": 18.8650, "lng": 79.4550},
    {"state": "Telangana", "district": "Mancherial", "city": "Mancherial", "stop_name": "Naspur", "lat": 18.8550, "lng": 79.4750},
    {"state": "Telangana", "district": "Mancherial", "city": "Mancherial", "stop_name": "Ramakrishnapur", "lat": 18.8850, "lng": 79.4850},

    # Nirmal
    {"state": "Telangana", "district": "Nirmal", "city": "Nirmal", "stop_name": "Bus Station", "lat": 19.0960, "lng": 78.3430},
    {"state": "Telangana", "district": "Nirmal", "city": "Nirmal", "stop_name": "Bhainsa Road", "lat": 19.0920, "lng": 78.3380},
    {"state": "Telangana", "district": "Nirmal", "city": "Nirmal", "stop_name": "Khanapur Road", "lat": 19.1000, "lng": 78.3500},
    {"state": "Telangana", "district": "Nirmal", "city": "Nirmal", "stop_name": "Mamada Road", "lat": 19.1050, "lng": 78.3480},
    {"state": "Telangana", "district": "Nirmal", "city": "Nirmal", "stop_name": "Son Road", "lat": 19.0880, "lng": 78.3350},

    # Jagtial
    {"state": "Telangana", "district": "Jagtial", "city": "Jagtial", "stop_name": "Bus Station", "lat": 18.7940, "lng": 78.9120},
    {"state": "Telangana", "district": "Jagtial", "city": "Jagtial", "stop_name": "Metpally Road", "lat": 18.7900, "lng": 78.9050},
    {"state": "Telangana", "district": "Jagtial", "city": "Jagtial", "stop_name": "Korutla Road", "lat": 18.7980, "lng": 78.9000},
    {"state": "Telangana", "district": "Jagtial", "city": "Jagtial", "stop_name": "Dharmapuri Road", "lat": 18.8020, "lng": 78.9200},

    # Peddapalli (Ramagundam)
    {"state": "Telangana", "district": "Peddapalli", "city": "Ramagundam", "stop_name": "Ramagundam Bus Station", "lat": 18.8030, "lng": 79.4500},
    {"state": "Telangana", "district": "Peddapalli", "city": "Ramagundam", "stop_name": "Peddapalli Road", "lat": 18.7950, "lng": 79.4420},
    {"state": "Telangana", "district": "Peddapalli", "city": "Ramagundam", "stop_name": "Godavarikhani", "lat": 18.7520, "lng": 79.5130},
    {"state": "Telangana", "district": "Peddapalli", "city": "Ramagundam", "stop_name": "NTPC Junction", "lat": 18.7750, "lng": 79.4650},
    {"state": "Telangana", "district": "Peddapalli", "city": "Ramagundam", "stop_name": "Manthani Road", "lat": 18.7880, "lng": 79.4750},

    # Karimnagar
    {"state": "Telangana", "district": "Karimnagar", "city": "Karimnagar", "stop_name": "Bus Station", "lat": 18.4386, "lng": 79.1288},
    {"state": "Telangana", "district": "Karimnagar", "city": "Karimnagar", "stop_name": "Court Chowrasta", "lat": 18.4410, "lng": 79.1320},
    {"state": "Telangana", "district": "Karimnagar", "city": "Karimnagar", "stop_name": "Kothapalli", "lat": 18.4520, "lng": 79.1150},
    {"state": "Telangana", "district": "Karimnagar", "city": "Karimnagar", "stop_name": "Vavilalapally", "lat": 18.4320, "lng": 79.1250},
    {"state": "Telangana", "district": "Karimnagar", "city": "Karimnagar", "stop_name": "Manakondur Road", "lat": 18.4280, "lng": 79.1450},

    # Rajanna Sircilla
    {"state": "Telangana", "district": "Rajanna Sircilla", "city": "Sircilla", "stop_name": "Bus Station", "lat": 18.3880, "lng": 78.8350},
    {"state": "Telangana", "district": "Rajanna Sircilla", "city": "Sircilla", "stop_name": "Vemulawada Road", "lat": 18.3950, "lng": 78.8420},
    {"state": "Telangana", "district": "Rajanna Sircilla", "city": "Sircilla", "stop_name": "Karimnagar Road", "lat": 18.3900, "lng": 78.8480},
    {"state": "Telangana", "district": "Rajanna Sircilla", "city": "Sircilla", "stop_name": "Mustabad Road", "lat": 18.3820, "lng": 78.8280},

    # Warangal
    {"state": "Telangana", "district": "Warangal", "city": "Warangal", "stop_name": "Hanamkonda Bus Station", "lat": 18.0076, "lng": 79.5540},
    {"state": "Telangana", "district": "Warangal", "city": "Warangal", "stop_name": "Kazipet Bus Station", "lat": 17.9780, "lng": 79.5020},
    {"state": "Telangana", "district": "Warangal", "city": "Warangal", "stop_name": "Warangal Bus Station", "lat": 17.9689, "lng": 79.5941},
    {"state": "Telangana", "district": "Warangal", "city": "Warangal", "stop_name": "Mulugu Road", "lat": 18.0120, "lng": 79.5750},
    {"state": "Telangana", "district": "Warangal", "city": "Warangal", "stop_name": "Nakkalagutta", "lat": 18.0010, "lng": 79.5600},

    # Jangaon
    {"state": "Telangana", "district": "Jangaon", "city": "Jangaon", "stop_name": "Bus Station", "lat": 17.7220, "lng": 79.1550},
    {"state": "Telangana", "district": "Jangaon", "city": "Jangaon", "stop_name": "Station Road", "lat": 17.7240, "lng": 79.1580},
    {"state": "Telangana", "district": "Jangaon", "city": "Jangaon", "stop_name": "Warangal Road", "lat": 17.7280, "lng": 79.1650},
    {"state": "Telangana", "district": "Jangaon", "city": "Jangaon", "stop_name": "Hyderabad Road", "lat": 17.7180, "lng": 79.1480},

    # Mahabubabad
    {"state": "Telangana", "district": "Mahabubabad", "city": "Mahabubabad", "stop_name": "Bus Station", "lat": 17.5980, "lng": 80.0020},
    {"state": "Telangana", "district": "Mahabubabad", "city": "Mahabubabad", "stop_name": "Dornakal Road", "lat": 17.5920, "lng": 79.9980},
    {"state": "Telangana", "district": "Mahabubabad", "city": "Mahabubabad", "stop_name": "Warangal Road", "lat": 17.6050, "lng": 80.0080},
    {"state": "Telangana", "district": "Mahabubabad", "city": "Mahabubabad", "stop_name": "Narsampet Road", "lat": 17.6020, "lng": 80.0120},

    # Jayashankar Bhupalpally
    {"state": "Telangana", "district": "Jayashankar Bhupalpally", "city": "Bhupalpally", "stop_name": "Bus Station", "lat": 18.4320, "lng": 79.8650},
    {"state": "Telangana", "district": "Jayashankar Bhupalpally", "city": "Bhupalpally", "stop_name": "Warangal Road", "lat": 18.4280, "lng": 79.8600},
    {"state": "Telangana", "district": "Jayashankar Bhupalpally", "city": "Bhupalpally", "stop_name": "Mulugu Road", "lat": 18.4380, "lng": 79.8720},
    {"state": "Telangana", "district": "Jayashankar Bhupalpally", "city": "Bhupalpally", "stop_name": "Mahadevpur Road", "lat": 18.4420, "lng": 79.8780},

    # Mulugu
    {"state": "Telangana", "district": "Mulugu", "city": "Mulugu", "stop_name": "Bus Station", "lat": 18.1920, "lng": 79.9420},
    {"state": "Telangana", "district": "Mulugu", "city": "Mulugu", "stop_name": "Eturnagaram Road", "lat": 18.1980, "lng": 79.9500},
    {"state": "Telangana", "district": "Mulugu", "city": "Mulugu", "stop_name": "Warangal Road", "lat": 18.1880, "lng": 79.9350},
    {"state": "Telangana", "district": "Mulugu", "city": "Mulugu", "stop_name": "Venkatapur Road", "lat": 18.1950, "lng": 79.9480},

    # Khammam
    {"state": "Telangana", "district": "Khammam", "city": "Khammam", "stop_name": "Bus Station", "lat": 17.2473, "lng": 80.1514},
    {"state": "Telangana", "district": "Khammam", "city": "Khammam", "stop_name": "Wyra Road", "lat": 17.2430, "lng": 80.1580},
    {"state": "Telangana", "district": "Khammam", "city": "Khammam", "stop_name": "Nehru Nagar", "lat": 17.2520, "lng": 80.1450},
    {"state": "Telangana", "district": "Khammam", "city": "Khammam", "stop_name": "Mamata Hospital Road", "lat": 17.2580, "lng": 80.1620},
    {"state": "Telangana", "district": "Khammam", "city": "Khammam", "stop_name": "Kothagudem Road", "lat": 17.2400, "lng": 80.1680},

    # Bhadradri Kothagudem
    {"state": "Telangana", "district": "Bhadradri Kothagudem", "city": "Kothagudem", "stop_name": "Bus Station", "lat": 17.5500, "lng": 80.6180},
    {"state": "Telangana", "district": "Bhadradri Kothagudem", "city": "Kothagudem", "stop_name": "Palvancha Road", "lat": 17.5550, "lng": 80.6280},
    {"state": "Telangana", "district": "Bhadradri Kothagudem", "city": "Kothagudem", "stop_name": "Bhadrachalam Road", "lat": 17.5620, "lng": 80.6350},
    {"state": "Telangana", "district": "Bhadradri Kothagudem", "city": "Kothagudem", "stop_name": "Kothagudem Main Road", "lat": 17.5480, "lng": 80.6150},

    # Suryapet
    {"state": "Telangana", "district": "Suryapet", "city": "Suryapet", "stop_name": "Bus Station", "lat": 17.1400, "lng": 79.6230},
    {"state": "Telangana", "district": "Suryapet", "city": "Suryapet", "stop_name": "Kodad Road", "lat": 17.1350, "lng": 79.6320},
    {"state": "Telangana", "district": "Suryapet", "city": "Suryapet", "stop_name": "Huzurnagar Road", "lat": 17.1300, "lng": 79.6200},
    {"state": "Telangana", "district": "Suryapet", "city": "Suryapet", "stop_name": "Hyderabad Road", "lat": 17.1450, "lng": 79.6150},
    {"state": "Telangana", "district": "Suryapet", "city": "Suryapet", "stop_name": "Vijayawada Road", "lat": 17.1380, "lng": 79.6350},

    # Nalgonda
    {"state": "Telangana", "district": "Nalgonda", "city": "Nalgonda", "stop_name": "Bus Station", "lat": 17.0544, "lng": 79.2671},
    {"state": "Telangana", "district": "Nalgonda", "city": "Nalgonda", "stop_name": "Miryalaguda Road", "lat": 17.0480, "lng": 79.2720},
    {"state": "Telangana", "district": "Nalgonda", "city": "Nalgonda", "stop_name": "Devarakonda Road", "lat": 17.0420, "lng": 79.2580},
    {"state": "Telangana", "district": "Nalgonda", "city": "Nalgonda", "stop_name": "Hyderabad Road", "lat": 17.0600, "lng": 79.2600},
    {"state": "Telangana", "district": "Nalgonda", "city": "Nalgonda", "stop_name": "Nakrekal Road", "lat": 17.0650, "lng": 79.2780},

    # Yadadri Bhuvanagiri
    {"state": "Telangana", "district": "Yadadri Bhuvanagiri", "city": "Bhongir", "stop_name": "Bus Station", "lat": 17.5110, "lng": 78.8880},
    {"state": "Telangana", "district": "Yadadri Bhuvanagiri", "city": "Bhongir", "stop_name": "Choutuppal Road", "lat": 17.5050, "lng": 78.8820},
    {"state": "Telangana", "district": "Yadadri Bhuvanagiri", "city": "Bhongir", "stop_name": "Warangal Road", "lat": 17.5180, "lng": 78.8950},
    {"state": "Telangana", "district": "Yadadri Bhuvanagiri", "city": "Bhongir", "stop_name": "Hyderabad Road", "lat": 17.5080, "lng": 78.8800},

    # Mahabubnagar
    {"state": "Telangana", "district": "Mahabubnagar", "city": "Mahabubnagar", "stop_name": "Bus Station", "lat": 16.7488, "lng": 78.0035},
    {"state": "Telangana", "district": "Mahabubnagar", "city": "Mahabubnagar", "stop_name": "Jadcherla Road", "lat": 16.7600, "lng": 78.0200},
    {"state": "Telangana", "district": "Mahabubnagar", "city": "Mahabubnagar", "stop_name": "Raichur Road", "lat": 16.7400, "lng": 77.9920},
    {"state": "Telangana", "district": "Mahabubnagar", "city": "Mahabubnagar", "stop_name": "Bhoothpur Road", "lat": 16.7350, "lng": 78.0100},
    {"state": "Telangana", "district": "Mahabubnagar", "city": "Mahabubnagar", "stop_name": "Narayanpet Road", "lat": 16.7450, "lng": 77.9850},

    # Narayanpet
    {"state": "Telangana", "district": "Narayanpet", "city": "Narayanpet", "stop_name": "Bus Station", "lat": 16.7430, "lng": 77.4980},
    {"state": "Telangana", "district": "Narayanpet", "city": "Narayanpet", "stop_name": "Kosgi Road", "lat": 16.7480, "lng": 77.5050},
    {"state": "Telangana", "district": "Narayanpet", "city": "Narayanpet", "stop_name": "Mahabubnagar Road", "lat": 16.7400, "lng": 77.5100},
    {"state": "Telangana", "district": "Narayanpet", "city": "Narayanpet", "stop_name": "Makthal Road", "lat": 16.7350, "lng": 77.4920},

    # Nagarkurnool
    {"state": "Telangana", "district": "Nagarkurnool", "city": "Nagarkurnool", "stop_name": "Bus Station", "lat": 16.4850, "lng": 78.3180},
    {"state": "Telangana", "district": "Nagarkurnool", "city": "Nagarkurnool", "stop_name": "Kalwakurthy Road", "lat": 16.4920, "lng": 78.3250},
    {"state": "Telangana", "district": "Nagarkurnool", "city": "Nagarkurnool", "stop_name": "Achampet Road", "lat": 16.4780, "lng": 78.3200},
    {"state": "Telangana", "district": "Nagarkurnool", "city": "Nagarkurnool", "stop_name": "Mahabubnagar Road", "lat": 16.4880, "lng": 78.3100},

    # Jogulamba Gadwal
    {"state": "Telangana", "district": "Jogulamba Gadwal", "city": "Gadwal", "stop_name": "Bus Station", "lat": 16.2300, "lng": 77.8000},
    {"state": "Telangana", "district": "Jogulamba Gadwal", "city": "Gadwal", "stop_name": "Alampur Road", "lat": 16.2250, "lng": 77.8080},
    {"state": "Telangana", "district": "Jogulamba Gadwal", "city": "Gadwal", "stop_name": "Raichur Road", "lat": 16.2350, "lng": 77.7920},
    {"state": "Telangana", "district": "Jogulamba Gadwal", "city": "Gadwal", "stop_name": "Kurnool Road", "lat": 16.2200, "lng": 77.8050},

    # Wanaparthy
    {"state": "Telangana", "district": "Wanaparthy", "city": "Wanaparthy", "stop_name": "Bus Station", "lat": 16.3620, "lng": 78.0620},
    {"state": "Telangana", "district": "Wanaparthy", "city": "Wanaparthy", "stop_name": "Pebbair Road", "lat": 16.3550, "lng": 78.0580},
    {"state": "Telangana", "district": "Wanaparthy", "city": "Wanaparthy", "stop_name": "Kothakota Road", "lat": 16.3680, "lng": 78.0680},
    {"state": "Telangana", "district": "Wanaparthy", "city": "Wanaparthy", "stop_name": "Mahabubnagar Road", "lat": 16.3720, "lng": 78.0600},

    # Vikarabad
    {"state": "Telangana", "district": "Vikarabad", "city": "Vikarabad", "stop_name": "Bus Station", "lat": 17.3364, "lng": 77.9048},
    {"state": "Telangana", "district": "Vikarabad", "city": "Vikarabad", "stop_name": "Tandur Road", "lat": 17.3320, "lng": 77.8980},
    {"state": "Telangana", "district": "Vikarabad", "city": "Vikarabad", "stop_name": "Parigi Road", "lat": 17.3280, "lng": 77.9080},
    {"state": "Telangana", "district": "Vikarabad", "city": "Vikarabad", "stop_name": "Hyderabad Road", "lat": 17.3420, "lng": 77.9150},
]

def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Geodesic distance calculation in kilometers."""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def find_nearest_dataset_stop(lat: float, lng: float, preferred_city: Optional[str] = None) -> Dict[str, Any]:
    """Finds the nearest boarding point from the master dataset."""
    candidates = MASTER_STOPS_DATASET
    if preferred_city:
        city_lower = preferred_city.strip().lower()
        matching_city = [s for s in MASTER_STOPS_DATASET if s["city"].lower() == city_lower]
        if matching_city:
            candidates = matching_city

    best = min(candidates, key=lambda s: haversine_km(lat, lng, s["lat"], s["lng"]))
    dist = haversine_km(lat, lng, best["lat"], best["lng"])
    return {
        "stop_name": best["stop_name"],
        "city": best["city"],
        "district": best["district"],
        "state": best["state"],
        "display_name": f"{best['stop_name']}, {best['city']} ({best['district']}, {best['state']})",
        "short_name": f"{best['stop_name']} - {best['city']}",
        "lat": best["lat"],
        "lng": best["lng"],
        "distance_offset_km": round(dist, 2)
    }

def get_city_boarding_points(city_name: str) -> List[Dict[str, Any]]:
    """Returns all boarding points for a given city in the dataset."""
    c_lower = city_name.strip().lower()
    return [s for s in MASTER_STOPS_DATASET if s["city"].lower() == c_lower]
