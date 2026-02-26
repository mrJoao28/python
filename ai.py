import cv2
import time
import threading
import queue
from PIL import Image


from transformers import pipeline
import pyttsx3

speech_queue = queue.Queue()

def tts_worker():
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    
    while True:
        text = speech_queue.get()
        if text is None:
            break
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")
        speech_queue.task_done()

def main():
    print("Loading Hugging Face model... (This might take a minute on CPU)")
    
    try:
        detector = pipeline("object-detection", model="hustvl/yolos-tiny", device=-1)
    except Exception as e:
        print(f"Failed to load model: {e}")
        return

    print("Model loaded successfully!")
    print("Starting webcam...")
    
    threading.Thread(target=tts_worker, daemon=True).start()
    
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    if not cap.isOpened():
        print("Camera 0 failed with DirectShow, trying camera 1...")
        cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
        
    if not cap.isOpened():
        print("Camera 1 failed with DirectShow, trying fallback to default backend on index 0...")
        cap = cv2.VideoCapture(0)
        
    if not cap.isOpened():
        print("Error: Could not open any camera. Please check your Windows privacy settings.")
        return

    print("Camera is active. Press 'q' in the video window to quit.")
    
    last_spoken_object = None
    last_spoken_time = 0
    
    last_inference_time = 0
    inference_interval = 1.0 
    current_detections = []
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break
            
        current_time = time.time()
        
        if (current_time - last_inference_time) >= inference_interval:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_frame)
            
            results = detector(pil_image)
            
            current_detections = [res for res in results if res['score'] > 0.80]
            last_inference_time = current_time
            
            if current_detections:
                best_match = max(current_detections, key=lambda x: x['score'])
                label = best_match['label']
                
                if label != last_spoken_object or (current_time - last_spoken_time) > 5.0:
                    print(f"I see a: {label} (Confidence: {best_match['score']:.2f})")
                    speech_queue.put(f"I see a {label}")
                    
                    last_spoken_object = label
                    last_spoken_time = current_time
        
        for res in current_detections:
            box = res['box']
            label = res['label']
            score = res['score']
            
            cv2.rectangle(frame, (box['xmin'], box['ymin']), (box['xmax'], box['ymax']), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} {score:.2f}", (box['xmin'], box['ymin'] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                        
        cv2.imshow("AI Object Scanner", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    
    speech_queue.put(None)

if __name__ == '__main__':
    main()
