import io

from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.responses import StreamingResponse
import subprocess
import tempfile
import os

app = FastAPI()


@app.post('/')
async def process_video(file: UploadFile, command: str = Form(...)):
    with tempfile.TemporaryDirectory() as tmpdir:
        input_path = os.path.join(tmpdir, 'input.mp4')
        output_path = os.path.join(tmpdir, 'output.mp4')

        with open(input_path, 'wb') as f:
            f.write(await file.read())

        cmd = [
            'ffmpeg', '-y', '-i', input_path,
            *command.split(), output_path
        ]
        try:
            subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
        except subprocess.CalledProcessError as e:
            raise HTTPException(
                status_code=400,
                detail={
                    'error': 'ffmpeg error',
                    'return_code': e.returncode,
                    'stderr': e.stderr.strip(),
                    'stdout': e.stdout.strip()
                }
            )
        with open(output_path, 'rb') as f:
            video_data = f.read()

        return StreamingResponse(
            io.BytesIO(video_data),
            media_type='video/mp4',
            headers={
                'Content-Disposition': 'attachment; filename=output.mp4'
            }
        )
