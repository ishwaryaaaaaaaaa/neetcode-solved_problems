class StockSpanner {
    stack<pair<int,int>> st; // {price, span}
public:
    StockSpanner() {}

    int next(int price) {
        int count = 1; // today counts
        while (!st.empty() && st.top().first <= price) {
            count += st.top().second; // take its whole span
            st.pop();
        }
        st.push({price, count});
        return count;
    }
};