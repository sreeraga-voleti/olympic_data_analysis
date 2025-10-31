import streamlit as st
import pandas as pd

st.set_page_config(page_title="Olympic Dataset Analysis", layout="wide")
st.title("🏅 Olympic Dataset Analysis")

uploaded_file = st.file_uploader("Upload your Olympic dataset (.csv)", type=["csv"])

if uploaded_file is not None:
    txns = pd.read_csv(uploaded_file, sep="\t")
    txns.columns = ["ATHLETE", "AGE", "COUNTRY", "YEAR", "DATE", "TYPE_OF_SPORT",
                    "GOLD_MEDAL", "SILVER_MEDAL", "BRONZE_MEDAL", "TOTAL_NO_OF_MEDALS"]
    st.success("✅ File uploaded successfully!")
    st.write("### Preview of Data")
    st.dataframe(txns.head())

    # Rounded values
    txns = txns.round({'GOLD_MEDAL': 0, 'SILVER_MEDAL': 0, 'BRONZE_MEDAL': 0, 'TOTAL_NO_OF_MEDALS': 0})

    st.markdown("---")

    with st.expander("Total medals won by each athlete"):
        b = (txns.groupby('ATHLETE')['TOTAL_NO_OF_MEDALS'].sum()
             .sort_values(ascending=False).reset_index())
        st.dataframe(b)

    with st.expander("Athlete with the highest number of gold medals"):
        st.write(txns.groupby('ATHLETE')['GOLD_MEDAL'].sum().idxmax())

    with st.expander("Country with the most total medals"):
        c = (txns.groupby('COUNTRY')['TOTAL_NO_OF_MEDALS'].sum()
             .sort_values(ascending=False).reset_index())
        st.dataframe(c)

    with st.expander("Total medal count per year"):
        t = (txns.groupby('YEAR')['TOTAL_NO_OF_MEDALS'].sum()
             .sort_values(ascending=False).reset_index())
        st.dataframe(t)

    with st.expander("Medals won by each country in each sport"):
        pivot = pd.pivot_table(txns, values='TOTAL_NO_OF_MEDALS',
                               index='COUNTRY', columns='TYPE_OF_SPORT',
                               aggfunc='sum', fill_value=0)
        st.dataframe(pivot)

    with st.expander("Sport contributing the most medals overall"):
        b = txns.groupby('TYPE_OF_SPORT')['TOTAL_NO_OF_MEDALS'].sum().sort_values(ascending=False).reset_index()
        st.dataframe(b.head())

    with st.expander("Athletes who participated in multiple Olympic years"):
        b = txns.groupby('ATHLETE')['YEAR'].nunique()[lambda x: x > 1].reset_index()
        st.dataframe(b)

    with st.expander("Total medal count by country"):
        st.dataframe(txns.groupby('COUNTRY')['TOTAL_NO_OF_MEDALS'].sum().sort_values(ascending=False).reset_index())

    with st.expander("Percentage of gold, silver, and bronze medals"):
        medal_sum = txns[['GOLD_MEDAL', 'SILVER_MEDAL', 'BRONZE_MEDAL']].sum()
        st.write((medal_sum / medal_sum.sum()) * 100)

    with st.expander("Average age of medal winners"):
        medal_winners = txns[(txns['GOLD_MEDAL'] > 0) | (txns['SILVER_MEDAL'] > 0) | (txns['BRONZE_MEDAL'] > 0)]
        average_age = medal_winners['AGE'].mean()
        st.write("Average age of medal winners:", average_age)

    with st.expander("Relationship between athlete age and total medals"):
        relation = txns['AGE'].corr(txns['TOTAL_NO_OF_MEDALS'])
        st.write(relation)

    with st.expander("Year with highest number of gold medals"):
        st.write(txns.groupby('YEAR')['GOLD_MEDAL'].sum().idxmax())

    with st.expander("Medal count of United States vs other countries"):
        s = txns.groupby('COUNTRY')['TOTAL_NO_OF_MEDALS'].sum().sort_values(ascending=False).reset_index()
        st.dataframe(s)

    with st.expander("Athletes who won medals in multiple Olympic years"):
        multi_year_athletes = txns.groupby('ATHLETE')['YEAR'].nunique()
        multi_year_athletes = multi_year_athletes[multi_year_athletes > 1].reset_index()
        st.dataframe(multi_year_athletes)

    with st.expander("Total number of medals per sport category"):
        medals = txns.groupby('TYPE_OF_SPORT')['TOTAL_NO_OF_MEDALS'].sum().reset_index()
        st.dataframe(medals)

    with st.expander("Country dominating in swimming events"):
        swim = txns[txns['TYPE_OF_SPORT'] == 'Swimming']
        st.write(swim.groupby('COUNTRY')['TOTAL_NO_OF_MEDALS'].sum().sort_values(ascending=False).head(1))

    with st.expander("Athletes who won same number of medals as Michael Phelps"):
        michael = txns[txns['ATHLETE'] == 'Michael Phelps']['TOTAL_NO_OF_MEDALS'].sum()
        same_as_michael = txns.groupby('ATHLETE')['TOTAL_NO_OF_MEDALS'].sum()
        same_as_michael = same_as_michael[same_as_michael == michael]
        st.dataframe(same_as_michael)

    with st.expander("Total medals won in each Olympic year"):
        total_medals = txns.groupby('YEAR')['TOTAL_NO_OF_MEDALS'].sum()
        st.dataframe(total_medals)

    with st.expander("Countries that improved performance in consecutive Olympics"):
        country_perf = txns.groupby(['COUNTRY', 'YEAR'])['TOTAL_NO_OF_MEDALS'].sum().reset_index()
        country_perf['Improved'] = country_perf.groupby('COUNTRY')['TOTAL_NO_OF_MEDALS'].diff() > 0
        improved_countries = country_perf[country_perf['Improved']]['COUNTRY'].unique()
        st.write(improved_countries)

    with st.expander("Average number of medals per athlete"):
        st.write(txns["TOTAL_NO_OF_MEDALS"].mean())

    with st.expander("Athletes who won at least one gold medal"):
        st.write(txns[txns["GOLD_MEDAL"] > 0]["ATHLETE"].nunique())

    with st.expander("Sport with most diverse medal-winning countries"):
        country_diversity = txns.groupby("TYPE_OF_SPORT")["COUNTRY"].nunique().reset_index(name="countries")
        most_diverse_sport = country_diversity.loc[country_diversity["countries"] == country_diversity["countries"].max()]
        st.dataframe(most_diverse_sport)

    with st.expander("Medal-to-athlete ratio for each country"):
        country_stats = (txns.groupby("COUNTRY").agg(TOTAL_NO_OF_MEDALS=("TOTAL_NO_OF_MEDALS", "sum"),
                                                     Athletes=("ATHLETE", "nunique")).reset_index())
        country_stats["Medal_to_Athlete_Ratio"] = country_stats["TOTAL_NO_OF_MEDALS"] / country_stats["Athletes"]
        st.dataframe(country_stats.head(10))

    with st.expander("Country with highest average gold medal count per year"):
        st.write(txns.groupby(["COUNTRY", "YEAR"])["GOLD_MEDAL"].sum().groupby("COUNTRY").mean().idxmax())

    with st.expander("Proportion of gold medals to total medals for each country"):
        gold_ratio = txns.groupby('COUNTRY')[['GOLD_MEDAL', 'TOTAL_NO_OF_MEDALS']].sum()
        gold_ratio['Proportion'] = gold_ratio['GOLD_MEDAL'] / gold_ratio['TOTAL_NO_OF_MEDALS']
        st.dataframe(gold_ratio[['Proportion']])

    with st.expander("Number of athletes participated for each country"):
        st.dataframe(txns.groupby("COUNTRY")["ATHLETE"].nunique().sort_values(ascending=False).reset_index())

    with st.expander("Top performers by total medal count"):
        medal_winners = txns[txns['TOTAL_NO_OF_MEDALS'].notnull()]
        athlete_medals = medal_winners.groupby('ATHLETE')['TOTAL_NO_OF_MEDALS'].sum().reset_index()
        athlete_medals.columns = ['Athlete', 'Total_Medals']
        top_athletes = athlete_medals.sort_values(by='Total_Medals', ascending=False)
        st.dataframe(top_athletes.head(10))

    with st.expander("Trend of total medals for each sport over time"):
        sport_trends = txns.groupby(['TYPE_OF_SPORT', 'YEAR'])['TOTAL_NO_OF_MEDALS'].sum().reset_index()
        sport_trends.columns = ['Sport', 'Year', 'Total_Medals']
        st.dataframe(sport_trends.head())

    with st.expander("Medal count by country for year 2012"):
        txns_2012 = txns[txns['YEAR'] == 2012]
        medals_2012 = txns_2012.groupby('COUNTRY')['TOTAL_NO_OF_MEDALS'].sum().reset_index()
        medals_2012.columns = ['COUNTRY', 'Total_Medals']
        st.dataframe(medals_2012.sort_values(by='Total_Medals', ascending=False).head(10))

    with st.expander("Youngest and oldest medal winners"):
        medal_winners = txns[txns['TOTAL_NO_OF_MEDALS'].notnull()]
        youngest = medal_winners.loc[medal_winners['AGE'].idxmin(), ['ATHLETE', 'AGE', 'TOTAL_NO_OF_MEDALS', 'TYPE_OF_SPORT', 'YEAR']]
        oldest = medal_winners.loc[medal_winners['AGE'].idxmax(), ['ATHLETE', 'AGE', 'TOTAL_NO_OF_MEDALS', 'TYPE_OF_SPORT', 'YEAR']]
        st.write("**Youngest Medal Winner:**")
        st.dataframe(youngest.to_frame().T)
        st.write("**Oldest Medal Winner:**")
        st.dataframe(oldest.to_frame().T)

    with st.expander("Athletes who won only bronze medals"):
        bronze_only = txns[(txns['BRONZE_MEDAL'] > 0) & (txns['GOLD_MEDAL'] == 0) & (txns['SILVER_MEDAL'] == 0)][['ATHLETE', 'COUNTRY', 'YEAR']]
        st.dataframe(bronze_only.head())

    with st.expander("Athletes who won medals in multiple sports"):
        multi_sport_athletes = txns.groupby('ATHLETE')['TYPE_OF_SPORT'].nunique().reset_index()
        multi_sport_athletes = multi_sport_athletes[multi_sport_athletes['TYPE_OF_SPORT'] > 1]
        st.dataframe(multi_sport_athletes)

    with st.expander("Gold medal trends across countries and years"):
        gold_trends = txns.groupby(['COUNTRY', 'YEAR'])['GOLD_MEDAL'].sum().reset_index()
        st.dataframe(gold_trends.head())
