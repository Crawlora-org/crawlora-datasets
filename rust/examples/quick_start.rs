use crawlora_datasets::{Client, DatasetsListParams, ModelDatasetsListResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.datasets.list(Default::default()).await?;
    let data: ModelDatasetsListResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
