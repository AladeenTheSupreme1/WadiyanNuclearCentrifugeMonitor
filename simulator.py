import time
import random
import json
from datetime import datetime

class CentrifugeSensor:
    def __init__(self, sensor_id):
        self.sensor_id = sensor_id
        self.base_temp = 45.0
        self.base_rpm = 60000
        self.base_vibration = 0.02
        self.is_running = True

    def get_reading(self):
        if not self.is_running:
            return None
        
        # Simulate slight Aladeen variations
        temp = self.base_temp + random.uniform(-2.0, 5.0)
        rpm = self.base_rpm + random.randint(-500, 500)
        vibration = self.base_vibration + random.uniform(-0.005, 0.01)
        
        # Pointy check: if it's not pointy enough, it might explode
        is_pointy = True # Of course it is pointy, the Supreme Leader decreed it!
        
        status = "ALADEEN"
        if temp > 60.0 or vibration > 0.05:
            status = "NOT_ALADEEN"

        return {
            "sensor_id": self.sensor_id,
            "timestamp": datetime.now().isoformat(),
            "temperature_c": round(temp, 2),
            "rpm": rpm,
            "vibration_mm_s": round(vibration, 4),
            "is_pointy": is_pointy,
            "status": status
        }

def main():
    print("☝️ ALADEEN NUCLEAR CENTRIFUGE MONITORING SYSTEM INITIALIZED ☝️")
    print("Checking sensors for pointiness and Aladeen-ness...")
    
    sensors = [CentrifugeSensor(f"WADIYA-CENT-0{i}") for i in range(1, 4)]
    
    try:
        while True:
            for sensor in sensors:
                data = sensor.get_reading()
                print(f"[{data['timestamp']}] {data['sensor_id']} | Temp: {data['temperature_c']}C | RPM: {data['rpm']} | Vib: {data['vibration_mm_s']} | Status: {data['status']}")
                
                # In a real IoT scenario, we'd send this to an MQTT broker or a database
                # For this nightly build, we log it to a simulated telemetry file
                with open("telemetry.log", "a") as f:
                    f.write(json.dumps(data) + "\n")
            
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nMonitoring suspended by Supreme Decree.")

if __name__ == "__main__":
    main()
