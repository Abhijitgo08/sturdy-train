# Margvedha Computer Vision Analytics 🚦

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Ultralytics YOLOv8](https://img.shields.io/badge/Ultralytics-YOLOv8-brightgreen.svg)](https://ultralytics.com)

## 🚀 Introduction

**Margvedha CV Analytics** is a **complete open-source traffic analysis pipeline** that converts raw video into actionable transportation metrics. Perfect for:

| Use Case | Output |
|----------|--------|
| Turning Movement Counts | Volumes by lane/turn |
| Speed Studies | Speed distributions, 85th percentile |
| Safety Analysis | Vehicle trajectories, near-misses |
| Signal Timing | Queue lengths, delays |
| Microsimulation Calibration | Ground truth trajectories |

**Key Features**:
- ✅ **YOLOv8 + ByteTrack** for robust detection/tracking
- ✅ **Interactive calibration** (no manual homography math)
- ✅ **Multi-lane support** (unlimited lanes per scene)
- ✅ **Real-world coordinates** (meters, km/h)
- ✅ **Minute-by-minute analytics** CSV export
- ✅ **Level of Service (LOS)** calculation (HCM 2016)

## 🎮 Quick Start (2 minutes)

```bash
# 1. Clone & install deps
git clone https://github.com/your-repo/margvedha-cv-analytics.git
cd margvedha-cv-analytics/SimJamComputerVision/Application
pip install -r requirements.txt

# 2. Run GUI
python MargvedhaCVAnalytics_fixed.py
```

**GUI Walkthrough**:
1. **Detection Tab** → Select video → Calibrate → Define lanes → Track → Get CSVs
2. **Analytics Tab** → Load CSVs → Export lane metrics + LOS

## 📊 Outputs Generated

```
output_folder/
├── vehicles-result.mp4 (tracked video)
├── lanes.csv (lane polygons)
├── vehicle_tracks_xy.csv (trajectories with img_x, img_y)
├── lane_metrics.csv (minute-by-minute: volume, speed, LOS)
├── cv_metrics.json (complete analysis)
└── calib_screens/ (calibration images)
```

**Sample lane_metrics.csv**:
```
Minute,lane_id,n_vehicles,avg_speed_kmh,avg_delay_s,los
1,1,5,32.4,8.5,C
1,2,3,45.2,3.2,A
2,1,7,28.9,12.1,D
```

## 🛠️ Installation (Production)

### Method 1: GUI Auto-Install (Recommended)
```
python MargvedhaCVAnalytics_fixed.py
```
→ Click **🔧 Dependencies** → Auto-installs everything

### Method 2: Manual
```bash
pip install ultralytics supervision==0.17.0 customtkinter opencv-python pandas pillow numpy torch torchvision
```

### Method 3: Development
```bash
pip install -r requirements.txt
pip install -e .
```

## 🎯 Usage Examples

### Example 1: Intersection Turning Movement Counts
1. Load intersection CCTV (30fps MP4)
2. Calibrate ROI + define 8 approach lanes
3. Run detection (YOLOv8n + ByteTrack)
4. Export `lane_metrics.csv` → Excel pivot table by turn type

### Example 2: Speed Study
1. Load dashcam video through work zone
2. Calibrate using known distances
3. Get `lane_metrics.csv` → 85th percentile speeds

### Example 3: Safety (Conflict Analysis)
1. Load drone footage of intersection
2. Track all vehicles/pedestrians
3. Export trajectories → PostGIS/SUMO import

## 🔧 Customization

### YOLO Models
```
yolov8n.pt (fastest)
yolov8s.pt (balanced) 
yolov8m.pt (accurate)
yolov8l.pt (most accurate)
```

### GPU Acceleration
Auto-detected (CUDA). Force CPU:
```
Detection Tab → Force CPU ✓
```

## 📈 Sample Results

**Lane Metrics (LOS C/D typical urban)**:
```
Lane 1 (NB Left): Volume 420 veh/h, Speed 28 km/h, Delay 12s, LOS D
Lane 2 (NB Thru): Volume 780 veh/h, Speed 42 km/h, Delay 5s, LOS B
Lane 3 (SB Right): Volume 320 veh/h, Speed 35 km/h, Delay 8s, LOS C
```

## 🎓 Technical Details

**Pipeline**:
```
Video → YOLOv8 Detection → ByteTrack → Calibration → Real-world XY → Lane Assignment → HCM Metrics
```

**Delay Calculation** (HCM 2016):
```
Control Delay = Actual Time - Free Flow Time
Stopped Delay = Time(speed < 1.8 km/h)
LOS = f(delay)
```

**Lane Assignment**: Point-in-polygon (ray casting)


## 📄 License
MIT License - see [LICENSE](LICENSE)

YOLOv8 AGPL-3.0 compliance maintained.
🚦

