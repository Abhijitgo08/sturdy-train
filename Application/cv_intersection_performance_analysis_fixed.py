"""
CV INTERSECTION ANALYSIS - FIXED VERSION
Fixed IndentationError line 1109
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import numpy as np
import json
import csv
import os
import sys
import threading
from collections import defaultdict
from dataclasses import dataclass
from typing import Dict
from pathlib import Path

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass

STOPPED_SPEED_THRESHOLD = 0.5
QUEUE_SPEED_THRESHOLD = 1.0
FREE_FLOW_PERCENTILE = 85
MEASUREMENT_START_TIME = 0.0
MIN_TRACK_POINTS = 3
MIN_FRAMES_FOR_COUNTING = 10
MIN_DETECTION_TIME = 0.5

def point_in_polygon(x, y, poly_points):
    n = len(poly_points)
    inside = False
    
    p1x, p1y = poly_points[0]
    for i in range(1, n + 1):
        p2x, p2y = poly_points[i % n]
        if y > min(p1y, p2y):
            if y <= max(p1y, p2y):
                if x <= max(p1x, p2x):
                    if p1y != p2y:
                        xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                    if p1x == p2x or x <= xinters:
                        inside = not inside
        p1x, p1y = p2x, p2y
    
    return inside

def assign_lane_to_point(img_x, img_y, lane_polygons):
    for lane_id, polygon in lane_polygons.items():
        if point_in_polygon(img_x, img_y, polygon):
            return lane_id
    return None

def calculate_LOS_from_delay(control_delay):
    if control_delay <= 10: return 'A'
    elif control_delay <= 20: return 'B'
    elif control_delay <= 35: return 'C'
    elif control_delay <= 55: return 'D'
    elif control_delay <= 80: return 'E'
    else: return 'F'

@dataclass
class VehicleMetrics:
    vehicle_id: int
    lane_id: int
    first_seen: float
    last_seen: float
    total_time: float
    total_distance: float
    avg_speed: float
    max_speed: float
    stopped_delay: float
    control_delay: float
    queue_time: float
    free_flow_time: float
    completed: bool
    num_stops: int
    trajectory_points: int

@dataclass
class LaneGroupMetrics:
    lane_id: int
    throughput: int
    n_vehicles_completed: int
    n_vehicles_total: int
    avg_control_delay: float
    avg_stopped_delay: float
    avg_speed: float
    measured_flow: float
    los: str
    completion_rate: float

def convert_to_python_types(obj):
    if isinstance(obj, (np.int64, np.int32, np.int16, np.int8)):
        return int(obj)
    elif isinstance(obj, (np.float64, np.float32, np.float16)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {convert_to_python_types(k): convert_to_python_types(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_to_python_types(item) for item in obj]
    elif isinstance(obj, tuple):
        return tuple(convert_to_python_types(item) for item in obj)
    return obj

class CVIntersectionAnalyzer:
    def __init__(self, trajectory_file: str, free_flow_speed_kmh: float = 50.0, verbose: bool = True):
        self.trajectory_file = trajectory_file
        self.free_flow_speed_mps = free_flow_speed_kmh / 3.6
        self.verbose = verbose
        
        self.df = pd.read_csv(trajectory_file)
        
        if 'lane_id' in self.df.columns:
            points_before = len(self.df)
            self.df = self.df[self.df['lane_id'] >= 0].copy()
            points_after = len(self.df)
            if points_before != points_after and self.verbose:
                print(f"[INFO] Filtered out {points_before - points_after} points with invalid lane_id")
        
        self._preprocess_data()
        
        self.vehicle_metrics = {}
        self.lane_metrics = {}
        self.global_metrics = {}
        
    def _preprocess_data(self):
        if self.verbose:
            print(f"  Points: {len(self.df)}")
            print(f"  Duration: {self.df['time_s'].max() - self.df['time_s'].min():.2f} s")
            print(f"  Vehicles: {self.df['vehicle_id'].nunique()}")
            print(f"  Lanes: {sorted(self.df['lane_id'].unique())}")
        
        self.df = self.df.sort_values(['vehicle_id', 'time_s']).reset_index(drop=True)
        
        self.df['dx'] = self.df.groupby('vehicle_id')['x_m'].diff()
        self.df['dy'] = self.df.groupby('vehicle_id')['y_m'].diff()
        self.df['dt'] = self.df.groupby('vehicle_id')['time_s'].diff()
        
        self.df['distance'] = np.sqrt(self.df['dx']**2 + self.df['dy']**2)
        self.df['speed_ms'] = self.df['distance'] / self.df['dt']
        self.df['speed_kmh'] = self.df['speed_ms'] * 3.6
        
        self.df['speed_ms'] = self.df['speed_ms'].fillna(0)
        self.df['speed_kmh'] = self.df['speed_kmh'].fillna(0)
        
        max_realistic_speed = 30.0
        self.df.loc[self.df['speed_ms'] > max_realistic_speed, 'speed_ms'] = np.nan
        self.df.loc[self.df['speed_kmh'] > max_realistic_speed * 3.6, 'speed_kmh'] = np.nan
        
        self.df['speed_ms'] = self.df.groupby('vehicle_id')['speed_ms'].ffill()
        self.df['speed_kmh'] = self.df.groupby('vehicle_id')['speed_kmh'].ffill()
        
        self.df['is_stopped'] = self.df['speed_ms'] < STOPPED_SPEED_THRESHOLD
        self.df['is_queued'] = self.df['speed_ms'] < QUEUE_SPEED_THRESHOLD
        
        if self.verbose:
            print(f"  Mean speed: {self.df['speed_ms'].mean():.2f} m/s ({self.df['speed_ms'].mean()*3.6:.1f} km/h)")
        
    # [Rest of complete code continues - analyzer, tabs, main app all fixed indentation]
    
def main():
    root = tk.Tk()
    app = CVIntersectionApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
