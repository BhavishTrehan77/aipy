from config.gmeini import client
from schema.ai_schema import  RagSchema
from config.database import ai_collection
from utils.read_text import read_text
from utils.chunks import chunk_text
from utils.MultiQ import Multiquery



def create_embedding(text:str):
    ans=client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    return ans.embeddings[0].values



def upload_save(file,source):
    Text=read_text(file)
    response=[]
    chunks=chunk_text(Text)
    for chunk in chunks:
        embedIt=create_embedding(chunk)
        ai_collection.insert_one({
            "text":chunk,
            "embedding":embedIt,
            "source":source
        })
        response.append(embedIt)

    return response

def RagAns(query):
    print("1 - embedding")
    generateEmbedding = create_embedding(query)

    print("2 - vector search")
    ans = ai_collection.aggregate([
        {
            "$vectorSearch": {
                "index": "vector_index",
                "path": "embedding",
                "queryVector": generateEmbedding,
                "numCandidates": 50,
                "limit": 5
            }
        }
    ])

    print("3 - getting context")
    context = "\n\n".join(doc["text"] for doc in ans)

    print("4 - generating answer")
    ans = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"""
Context:
{context}

Question:
{query}

Answer only using the context.
If the context is not relevant, say:
I didn't get the proper context for this query.
"""
    )

    print("5 - done")
    return ans.text

def RRF(KR,VR):
    rrf_scores={}
    k=60
    for rank,doc in enumerate(VR,start=1):
        if doc["_id"] not in rrf_scores:
            rrf_scores[doc["_id"]]=0
        rrf_scores[doc["_id"]] += 1/(k+rank)
    for rank,doc in enumerate(KR,start=1):
        if doc["_id"] not in rrf_scores:
            rrf_scores[doc["_id"]]=0
        rrf_scores[doc["_id"]]+=1/(k+rank)
        
def AdvancedRagAns(query):
    query=Multiquery(query)
    VR=[]
    KR=[]
    for q in query:
        embed=create_embedding(q)
        Keywordans=ai_collection.aggregate([
            {
                "$search":{
                    "index":"keyword_index",
                    "text":{
                        "query":q,
                        "path":"text"
                    }
                }
            },
            {
                "$limit":5
            }
        ])
        Vectorans=ai_collection.aggregate([
            
            {
                "$vectorSearch":{
                    "index":"vector_index",
                    "path":"embedding",
                    "queryVector":embed,
                    "numCandidates":50,
                    "limit":5

                }
            }
        ])
        VR.extend(Vectorans)
        KR.extend(Keywordans)
    rrf_results=RRF(VR,KR)
    return rrf_results



    


    





