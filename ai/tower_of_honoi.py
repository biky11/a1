def toh(n,source,spare,destination):
    if(n==1):
        print(f"move disk 1 from {source} to {destination}")
        return
    toh(n-1,source,destination,spare)
    print(f"move disk {n} from {source} to {destination}")
    toh(n-1,spare,source,destination)


toh(3,'a','b','c');
