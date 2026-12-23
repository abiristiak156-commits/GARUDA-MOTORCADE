"""
Project: GARUDA-MOTORCADE | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.motorcade_ew_cyber import MotorcadeDefenseShield
from modules.convoy_route_opsec import VvipConvoyOperations

if __name__ == "__main__":
    shield = MotorcadeDefenseShield()
    ops = VvipConvoyOperations()
    print("RF DOME:", shield.activate_rcied_jamming_dome(433.0))
    print("CAN-BUS:", shield.inspect_vehicle_canbus(True, 0.4))
    print("ROUTE:", ops.compute_dynamic_vip_route(True))
    print("DECOY:", ops.obfuscate_decoy_convoy(3))
