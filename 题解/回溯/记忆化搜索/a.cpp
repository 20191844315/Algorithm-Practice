#include<stdio.h>
#include<string.h>
#include<stdlib.h>
#include<math.h>
#include<algorithm>
const double eps = 1e-8;
const int maxn = 16;
int n;
double d[maxn][1 << maxn | 1], cx[maxn], cy[maxn], ans;
inline double Sqr(double x){return x * x;}
inline double Dis(int cur, int nex) {return sqrt(Sqr(cx[cur] - cx[nex]) + Sqr(cy[cur] - cy[nex]));}
void DFS(int cur, int status, double dis)
{
    // cur: 当前考虑的奶酪
    // status: 已经吃掉的奶酪的二进制标记
    // dis: 当前已走距离
    // TODO: 处理递归终点更新答案，并完成路线回溯。可利用分支限界进行优化。
}
int main()
{
    while(scanf("%d", &n) != EOF)
    {
        for(int i = 1; i <= n; i ++)
            scanf("%lf%lf", &cx[i], &cy[i]);
        cx[0] = cy[0] = 0;
        ans = 1e9;
        memset(d, 0x42, sizeof(d));
        DFS(0, 0, 0);
        printf("%.2f\n", ans);
    }
    return 0;
}