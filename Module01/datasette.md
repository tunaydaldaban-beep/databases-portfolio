# Datasette 0.65.7

Run `uv run datasette module-01/telemetry.db -p 8001` after the generator and loader. The in-process client served these paths. The local links require the server.

- [Open filtered.png](http://127.0.0.1:8001/telemetry/readings?machine=cnc-02)
- [Open facet.png](http://127.0.0.1:8001/telemetry/readings?_facet=machine)
- [Open row 2](http://127.0.0.1:8001/telemetry/readings/2)
- [Open filtered.csv](http://127.0.0.1:8001/telemetry/readings.csv?machine=cnc-02&_size=50)
- [Open table.json](http://127.0.0.1:8001/telemetry/readings.json?_size=5)
- [Open dashboard.json](http://127.0.0.1:8001/telemetry.json?sql=SELECT%20machine%2C%20AVG%28spindle_load%29%20AS%20avg_load%0AFROM%20readings%0AWHERE%20time%28ts%29%20%3E%20%2718%3A00%3A00%27%0AGROUP%20BY%20machine%0AORDER%20BY%20avg_load%20DESC)
- [Open dashboard.csv](http://127.0.0.1:8001/telemetry.csv?sql=SELECT%20machine%2C%20AVG%28spindle_load%29%20AS%20avg_load%0AFROM%20readings%0AWHERE%20time%28ts%29%20%3E%20%2718%3A00%3A00%27%0AGROUP%20BY%20machine%0AORDER%20BY%20avg_load%20DESC)

The facet splits 172,800 records evenly across three machines. The [filtered export](filtered.csv) contains the first 50 cnc-02 rows. The [dashboard](dashboard.csv) uses a strict time comparison.

![Filtered readings](filtered.png)

![Machine counts](facet.png)
