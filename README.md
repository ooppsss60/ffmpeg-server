# FFMPEG server

* Python http server
* Allow parallel requests


## Build

`docker build -t ffmpeg-server .`

## Run

`docker run -p 8088:8088 -it ffmpeg-server`

With tmpfs 

`docker run --tmpfs /tmp:rw,size=1024m -p 8088:8088 -it ffmpeg-server`

## Usage

`curl --location 'http://127.0.0.1:8088/' \
--form 'file=@"input.mp4"' \
--form 'command="-vf scale=-2:100"' -o output.mp4`
