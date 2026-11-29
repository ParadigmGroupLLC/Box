import sys,json
from pywhispercpp.model import Model
out=open(sys.argv[2],'w',buffering=1)
def cb(seg):
    out.write(f"{seg.t0/100:.2f}\t{seg.t1/100:.2f}\t{seg.text}\n")
m=Model('/tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad/whisper/'+(sys.argv[3] if len(sys.argv)>3 else 'ggml-large-v3-turbo.bin'),n_threads=4,language='en',print_progress=False,print_realtime=False)
m.transcribe(sys.argv[1],new_segment_callback=cb)
out.write("END\n")
