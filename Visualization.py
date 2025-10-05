import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("TOI.csv")

df = load_data()

st.title("📊 Explore Exoplanet Data")

option = st.selectbox(
        "Choose a visualization:",
        (
            "Orbital Period Distribution",
            "Planet Radius Distribution",
            "Radius vs Orbital Period",
            "Radius vs Star Temperature",
            "Insolation vs Radius (Habitability)"
        )
    )

    # Orbital Period
if option == "Orbital Period Distribution":
        st.subheader("📊 Orbital Period Distribution")
        st.write("Most exoplanets found by TESS orbit their stars in just a few days to weeks.")
        fig = px.histogram(df, x="pl_orbper", nbins=50,
                           labels={"pl_orbper": "Orbital Period (days)"},
                           title="Orbital Periods of TESS Planets")
        st.plotly_chart(fig, use_container_width=True)

    # Planet Radius
elif option == "Planet Radius Distribution":
        st.subheader("🪐 Planet Size Distribution")
        st.write("Most exoplanets are between Earth and Neptune in size. Gas giants are less common.")
        fig = px.histogram(df, x="pl_rade", nbins=50,
                           labels={"pl_rade": "Planet Radius (Earth radii)"},
                           title="Distribution of Planet Sizes")
        st.plotly_chart(fig, use_container_width=True)

    # Radius vs Period
elif option == "Radius vs Orbital Period":
        st.subheader("📉 Planet Radius vs Orbital Period")
        st.write("This reveals clusters like 'Hot Jupiters' — large planets with very short orbits.")
        fig = px.scatter(df, x="pl_orbper", y="pl_rade",
                         hover_data=["toi", "tfopwg_disp"],
                         labels={"pl_orbper": "Orbital Period (days)", "pl_rade": "Planet Radius (Earth radii)"},
                         log_x=True, log_y=True)
        st.plotly_chart(fig, use_container_width=True)

    # Radius vs Star Temperature
elif option == "Radius vs Star Temperature":
        st.subheader("🌟 Planet Size vs Star Temperature")
        st.write("Shows how planet sizes vary with their host star's temperature.")
        fig = px.scatter(df, x="st_teff", y="pl_rade",
                         hover_data=["toi"],
                         labels={"st_teff": "Stellar Temperature (K)", "pl_rade": "Planet Radius (Earth radii)"},
                         title="Planet Radius vs Stellar Temperature")
        st.plotly_chart(fig, use_container_width=True)

    # Insolation vs Radius
elif option == "Insolation vs Radius (Habitability)":
        st.subheader("🌍 Habitability: Insolation vs Planet Size")
        st.write("Planets in the habitable zone receive similar starlight to Earth — key for potential life.")
        fig = px.scatter(df, x="pl_insol", y="pl_rade",
                         hover_data=["toi"],
                         labels={"pl_insol": "Insolation (Earth flux)", "pl_rade": "Planet Radius (Earth radii)"},
                         log_x=True, log_y=True,
                         title="Insolation vs Planet Radius")
        st.plotly_chart(fig, use_container_width=True)