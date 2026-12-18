from config.gmeini import client

def Reranker(query,documents):
    ans=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"""this is the current queyr which is {query}   and these are the documents {documents} your work is to check si the queruy is oky and i have documents also so how much these docuemnts are mathcing with the query so you have
        to rank the relvancy of these documents accroding to the query most relevant 1 least relevant 0 
        i shoudl return a strict valid JSON

        -should not return any markdown
        -do not reutnr any ans or any extra informatioin

        [
        {
            {
            "index":0,
            "score":0.95
            }
        }
        ]
        """
        
    )