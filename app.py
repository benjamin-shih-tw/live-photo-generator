import gradio as gr
import ffmpeg
from makelive import save_live_photo_pair_as_pvt
import tempfile
import os
import zipfile

def process_video(input_video_path):
    if not input_video_path:
        return None, "請先上傳一段影片！"
    
    # Create a temporary directory for processing
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Define output paths
        jpg_path = os.path.join(temp_dir, "LivePhoto.jpg")
        mov_path = os.path.join(temp_dir, "LivePhoto.mov")
        pvt_dir = os.path.join(temp_dir, "LivePhoto.pvt")
        zip_path = os.path.join(temp_dir, "LivePhoto_PVT.zip")
        
        # 1. Extract the first frame as the cover image
        (
            ffmpeg
            .input(input_video_path)
            .output(jpg_path, vframes=1, qscale=2)
            .overwrite_output()
            .run(quiet=True)
        )
        
        # 2. Convert/re-encode the video to standard H.264 MOV
        (
            ffmpeg
            .input(input_video_path)
            .output(mov_path, vcodec='libx264', pix_fmt='yuv420p', acodec='aac', strict='experimental')
            .overwrite_output()
            .run(quiet=True)
        )
        
        # 3. Use makelive to inject Apple MakerNote and package as .pvt bundle
        # pvt_path expects the directory to write the bundle into.
        asset_id, pvt_path = save_live_photo_pair_as_pvt(jpg_path, mov_path, pvt_path=temp_dir)
        
        # 4. Package the .pvt bundle into a ZIP file
        with zipfile.ZipFile(zip_path, 'w') as zipf:
            for root, dirs, files in os.walk(pvt_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Preserve the LivePhoto.pvt folder structure inside the zip
                    arcname = os.path.relpath(file_path, temp_dir)
                    zipf.write(file_path, arcname=arcname)
            
        return zip_path, f"轉換成功！Asset ID: {asset_id}\n這是一個更強大的 `.pvt` 封包！請下載 ZIP 檔案，在 Mac 上解壓縮後，您會得到一個 `LivePhoto.pvt` 檔案，請直接將它 AirDrop 給 iPhone！"
        
    except Exception as e:
        return None, f"發生錯誤：{str(e)}"

# Build the Gradio UI
with gr.Blocks(title="iOS 17 原況桌布產生器", theme=gr.themes.Soft()) as app:
    gr.Markdown(
        """
        # 📱 iOS 17 原況桌布產生器 (Live Photo Wallpaper Generator)
        
        將任何影片轉換為 **100% 支援 iOS 17 鎖定畫面動態桌布**的 Live Photo 格式。
        本工具使用 `makelive` 注入 Apple 專屬的底層 Metadata 並打包為最高相容性的 `.pvt` 格式！
        """
    )
    
    with gr.Row():
        with gr.Column():
            video_input = gr.Video(label="上傳您的影片 (建議 3~5 秒)")
            submit_btn = gr.Button("開始轉換 🚀", variant="primary")
            
        with gr.Column():
            file_output = gr.File(label="下載原況照片 (.pvt.zip)")
            status_output = gr.Textbox(label="狀態與教學", lines=4)
            
            gr.Markdown(
                """
                ### 💡 如何設定為桌布？(防失敗終極版)
                1. 在 **Mac 電腦上** 下載這個 ZIP 檔案並解壓縮。
                2. 解壓縮後，您會得到一個名為 `LivePhoto.pvt` 的檔案（Mac 會把它當成單一檔案顯示）。
                3. 直接對這個 `LivePhoto.pvt` 點右鍵 -> 分享 -> **AirDrop** 到您的 iPhone。
                4. iPhone 收到後會 100% 辨識為原況照片並自動存入相簿！
                """
            )
            
    submit_btn.click(
        fn=process_video,
        inputs=[video_input],
        outputs=[file_output, status_output]
    )

if __name__ == "__main__":
    app.launch(server_name="127.0.0.1", server_port=7860, inbrowser=True, share=True)
