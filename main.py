import cv2
import mediapipe as mp
import winsound
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from pathlib import Path


def main():
     BASE = Path(__file__).parent

     #DETECTOR
     base_options = python.BaseOptions(
     model_asset_path=str( BASE / "hand_landmarker.task")
     )

     options = vision.HandLandmarkerOptions(
     base_options=base_options,
     num_hands=1
     )

     detector = vision.HandLandmarker.create_from_options(options)

     gestur_sebelum = ""
     jumlah_stabil = 0

     #CAMERA
     camera= cv2.VideoCapture(0)
     if not camera.isOpened():
          print("Kamera tidak bisa terbuka!")
          exit()


     #FUNGSI UNTUK MENGHITUNG JARAK ANTAR JARI
     def jarak (a,b):
          return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5

     def jari_terbuka(tangan, tip, pip):
          pergelangan = tangan[0]
          return jarak(tangan[tip], pergelangan) > jarak(tangan[pip], pergelangan) * 1.1





     try:
          while True:
               success, frame = camera.read()
               if not success:
                    print("Kamera tidak bisa dibaca!")
                    break

               frame = cv2.flip(frame, 1)
               height, width, channel = frame.shape
               rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) 
               mp_image = mp.Image(
               image_format=mp.ImageFormat.SRGB,
               data=rgb_frame
               )
               result = detector.detect(mp_image)

               if result.hand_landmarks:

                    #DETEKSI JARI TERTUTUP/TERBUKA

                    tangan = result.hand_landmarks[0]
                    pergelangan = tangan [0]

                    jempol_open = jarak(tangan[4], pergelangan) > jarak(tangan[3], pergelangan) * 1.3
                    telunjuk_open = jari_terbuka(tangan, 8, 6)
                    tengah_open = jari_terbuka(tangan, 12, 10)
                    manis_open = jari_terbuka(tangan, 16, 14)
                    kelingking_open = jari_terbuka(tangan, 20, 18)



                    #BAGIAN KERANGKA TANGAN
                    for landmark in result.hand_landmarks[0]:
                         x = int(landmark.x * width)
                         y = int(landmark.y * height)
        
                         cv2.circle(frame, (x, y), 5, (255, 0, 0), -1)
        
                    for connection in vision.HandLandmarksConnections.HAND_CONNECTIONS:
                         start = connection.start
                         end = connection.end
                         landmark1 = result.hand_landmarks[0][start]
                         landmark2 = result.hand_landmarks[0][end]

                         x1 = int(landmark1.x * width)
                         y1 = int(landmark1.y * height)
                         x2 = int(landmark2.x * width)
                         y2 = int(landmark2.y * height)
                         cv2.line(frame, (x1,y1), (x2,y2), (0, 0, 255), 2)


                    #GESTUR

                    gestur = "Tidak ada gestur"
                    if not jempol_open and telunjuk_open and tengah_open and not manis_open and not kelingking_open:
                         gestur = "peace"
                    elif not jempol_open and not telunjuk_open and not tengah_open and not manis_open and not kelingking_open:
                         gestur = "kepal"
                    elif not jempol_open and telunjuk_open and not tengah_open and not manis_open and not kelingking_open:
                         gestur = "telunjuk"


                    #CEK STABIL
                    if gestur == gestur_sebelum:
                         jumlah_stabil += 1
                    else:
                         jumlah_stabil = 0
                         gestur_sebelum = gestur 

                    if jumlah_stabil >= 5:
                         #OUTPUT
                         if gestur == "peace":
                              gambar = cv2.imread(str(BASE / "docs" / "peace.jpeg"))
                              jumlah_stabil = 0
                              if gambar is None:
                                   print("gambar tidak ditemukan!")
                              else:
                                   h, w = gambar.shape[:2]
                                   gambar = cv2.resize(gambar, (int(w * 0.5), int(h * 0.5)))
                                   cv2.imshow("gambar", gambar)
                                   cv2.waitKey(2000)
                                   cv2.destroyWindow("gambar")
                    
                         elif gestur == "kepal":
                              winsound.Beep(1000, 500)
                              jumlah_stabil = 0
                         elif gestur == "telunjuk":
                              gambar = cv2.imread(str(BASE / "docs" / "karya.jpeg"))
                              jumlah_stabil = 0
                              if gambar is None:
                                   print("gambar tidak ditemukan!")
                              else:
                                   h, w = gambar.shape[:2]
                                   gambar = cv2.resize(gambar, (int(w * 0.5), int(h * 0.5)))
                                   cv2.imshow("gambar", gambar)
                                   cv2.waitKey(2000)
                                   cv2.destroyWindow("gambar")

                    cv2.putText(frame, f"gestur ={gestur}", (20, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

               else:
                    gestur_sebelum = ""
                    jumlah_stabil = 0
                    cv2.putText(frame, "Tangan tidak terdeteksi", (20, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)


               cv2.imshow("camera", frame)
               if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

     

     finally:
          detector.close()
          camera.release()
          cv2.destroyAllWindows()



if __name__ == "__main__":
     main()