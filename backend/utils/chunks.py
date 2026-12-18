
def chunk_text(text:str,textSize:int=500,overlap:int=50):
    words=text.split()
    chunks=[]
    for i in range(0,len(words),textSize-overlap):
        chunk=words[i:i+textSize]
        strchunk=" ".join(chunk)
        chunks.append(strchunk)
    return chunks
