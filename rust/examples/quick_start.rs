use crawlora_futgg::{Client, FutggFc27PlayersParams, ModelFutggResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .futgg
        .fc27_players(FutggFc27PlayersParams {
            count: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelFutggResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
