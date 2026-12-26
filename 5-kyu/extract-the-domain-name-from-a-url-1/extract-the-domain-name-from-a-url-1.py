def domain_name(url):
    url = url.split("//")[-1]
    domain = url.split("/")[0]
    
    if domain[:4]=="www.":
        domain = domain[4:]
        
    domain = domain.split(".")[0]
    
    return domain
    