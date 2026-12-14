#include<bits/stdc++.h>
using namespace std;

const int inf=0x3f3f3f3f;
struct Edge
{
    int to;
    int cap;
    int rev;//反向边

    Edge(int t,int c,int r):to(t),cap(c),rev(r){}
};

struct FlowGraph{
    vector<vector<Edge>>graph;
    vector<int>level;
    vector<int>iter;//弧优化数组
    int n,s,t;

    void Init(int n1,int s1,int t1){
        n=n1;
        s=s1;
        t=t1;
        graph.resize(n+1,vector<Edge>());
        level.resize(n+1);
        iter.resize(n+1);
    }

    void add_youxiange(int from,int to,int cap){
        graph[from].emplace_back(Edge(to,cap,graph[to].size()));
        graph[to].emplace_back(Edge(from,0,graph[from].size()-1));
    }
    void add_wuxiange(int from,int to,int cap){
        graph[from].emplace_back(Edge(to,cap,graph[to].size()));
        graph[to].emplace_back(Edge(from,cap,graph[from].size()-1));
    }
    bool bfs(){
        fill(level.begin(),level.end(),-1);
        queue <int> q;
        q.push(s);
        level[s]=0;
        
        while(!q.empty()){
            int u= q.front();
            q.pop();
            for (const auto& edge : graph[u]){
                if (edge.cap>0 && level[edge.to]<0){
                    level[edge.to]=level[u]+1;
                    if(edge.to==t){//如果是汇点
                         return true;
                    }
                    q.push(edge.to);
                }

            }
        }
        return false;
    }

    int dfs(int u,int flow){
        if(u==t)return flow;
        for(int& i=iter[u];i<graph[u].size();i++){
            Edge& edge=graph[u][i];
            if (edge.cap>0 && level[edge.to]==level[u]+1){
                int min_flow=min(flow,edge.cap);
                int increased=dfs(edge.to, min_flow);
                if(increased>0){
                    edge.cap -= increased;//减少正向边的容量
                    graph[edge.to][edge.rev].cap += increased;//把反向边的容量加回去
                    return increased;
                }
            }
        }
        return 0;
    }

    int max_flow(){
        int total_flow=0;
        while(bfs()){
            fill(iter.begin(), iter.end(), 0);
            while(int increased=dfs(s,inf)){
                total_flow+=increased;
            }
        }
        return total_flow;
    }
};
int main(){
    int n,m;
    while(cin>>n>>m){
        FlowGraph fg;
        fg.Init(n+1,1,2);
        for(int i=0;i<m;i++){
            int a,b,c;
            cin>>a>>b>>c;
            fg.add_wuxiange(a,b,c);
        }
        // for(int i=1;i<=n;i++){
        //     fg.add_e(0,i,inf);
        // }for(int i=n+1;i<=n+m;i++){
        //     fg.add_e(i,n+m+1,inf);
        // }
        cout<<fg.max_flow()<<endl;
    }
    return 0;
}