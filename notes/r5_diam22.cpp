// Nine-point proper bipartition, two permutations with positive weights 1,2.
// Build: cl /O2 /EHsc /std:c++17 r5_diam.cpp ; run: r5_diam.exe
#include <algorithm>
#include <array>
#include <cstdio>
#include <map>
#include <numeric>
#include <vector>
using Perm=std::array<int,9>;
using Row=std::array<int,512>;

Perm conjugate(const Perm& f,const Perm& p) {
    Perm ans{};
    for(int i=0;i<9;++i) ans[p[i]]=p[f[i]];
    return ans;
}
Row action(const Perm& p) {
    Row row{};
    for(int i=0;i<9;++i)
        for(int s=0;s<(1<<i);++s) row[s+(1<<i)]=row[s]+(1<<p[i]);
    return row;
}
// Dial search with distances at most twice the number of points in an orbit.
int eccentricity(const Row& a,const Row& b,int origin,int& far) {
    // At most two successful relaxations per vertex (weights 1,2).
    int dist[512], queue[1025], next[1025],head[1025];
    std::fill(dist,dist+512,1025);
    std::fill(head,head+1025,-1);
    int used=1,limit=0,diam=0;
    queue[0]=origin;next[0]=-1;head[0]=0;dist[origin]=0;
    for(int h=0;h<=limit;++h) for(int i=head[h];i!=-1;i=next[i]) {
        int s=queue[i];
        if(dist[s]!=h) continue;
        if(h>diam){diam=h;far=s;}
        for(int w=1;w<=2;++w) {
            int t=(w==1?a:b)[s];
            if(dist[t]<=h+w) continue;
            dist[t]=h+w;limit=std::max(limit,h+w);
            queue[used]=t;next[used]=head[h+w];head[h+w]=used++;
        }
    }
    return diam;
}
void run(int cut) {
    Perm id{};std::iota(id.begin(),id.end(),0);
    std::vector<Perm> group;
    Perm p=id;
    do {
        do {group.push_back(p);} while(std::next_permutation(p.begin()+cut,p.end()));
    } while(std::next_permutation(p.begin(),p.begin()+cut));
    std::map<Perm,int> index;
    for(int i=0;i<(int)group.size();++i) index[group[i]]=i;
    std::vector<char> seenA(group.size());
    int reps=0,pairs=0,largest=0, max22=0;
    long long coverage=0,violations=0;
    for(int i=0;i<(int)group.size();++i) {
        if(seenA[i])continue;
        ++reps;
        const Perm& a=group[i];const Row A=action(a);
        std::vector<Perm> central;
        for(auto& u:group) {
            Perm v=conjugate(a,u);seenA[index.at(v)]=1;
            if(v==a)central.push_back(u);
        }
        std::vector<char> seenB(group.size());
        for(int j=0;j<(int)group.size();++j) {
            if(seenB[j])continue;
            const Perm& b=group[j];int stab=0;
            for(auto& u:central) {
                Perm v=conjugate(b,u);seenB[index.at(v)]=1;
                if(v==b)++stab;
            }
            long long weight=group.size()/stab;
            coverage+=weight;++pairs;
            const Row B=action(b);int diameter=0;
            // Complements follow identical transitions, so one of each pair suffices.
            for(int s=1;s<256;++s) {
                int far=0;
                diameter=std::max(diameter,eccentricity(A,B,s,far));
            }
                        int dia22=0;
            for(int start=1;start<256;++start){
                int q[512],dist[512];
                std::fill(dist,dist+512,-1);dist[start]=0;q[0]=start;int end=1;
                for(int i=0;i<end;++i)for(int v:{A[q[i]],B[q[i]]})if(dist[v]<0){q[end++]=v;dist[v]=2+dist[q[i]];dia22=std::max(dia22,dist[v]);}
            }
            if(diameter>largest || dia22>max22){
                std::printf("record %d %d %d ",cut,diameter,dia22);for(int x:a)std::printf("%d",x);std::printf(" ");for(int x:b)std::printf("%d",x);std::puts("");}
            largest=std::max(largest,diameter);max22=std::max(max22,dia22);
            if(diameter>40){
                violations+=weight;
                if(violations==weight) {
                    std::printf("first exception cut %d: ",cut);
                    for(int x:a)std::printf("%d",x);
                    std::printf(" ");for(int x:b)std::printf("%d",x);
                    std::printf(" diameter %d\n",diameter);
                }
            }
        }
    }
    if(coverage!=(long long)group.size()*(long long)group.size())std::abort();
    std::printf("cut=%d group=%zu first_reps=%d pair_reps=%d coverage=%lld max=%d above40=%lld\n",
        cut,group.size(),reps,pairs,coverage,largest,violations);
    std::printf("max22 %d %d\n",cut,max22);std::fflush(stdout);
}
int main(){for(int c=1;c<=4;++c)run(c);}

